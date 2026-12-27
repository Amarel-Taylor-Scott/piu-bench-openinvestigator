"""Mechanical conformance gates enforcing Rule 01, Rule 02, Unicode dash hygiene, and wording hygiene."""

from __future__ import annotations

import ast
import base64
import json
import re
from pathlib import Path
from typing import Any

from .grid_runtime import NodeGrid

ALLOWED_IDENTITY_NUMBERS = {0, 1, -1, 0.0, 1.0, -1.0}


class ZeroHardcodedValuesAstGate:
    """AST scanner verifying operational Python modules use only canonical identity numbers."""

    @staticmethod
    def scan_file(path: Path) -> list[dict[str, Any]]:
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source, filename=str(path))
        violations: list[dict[str, Any]] = []

        def _visit(node: ast.AST, scope: str) -> None:
            if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
                if (
                    isinstance(node.operand, ast.Constant)
                    and isinstance(node.operand.value, (int, float))
                    and not isinstance(node.operand.value, bool)
                ):
                    val = -node.operand.value
                    if val not in ALLOWED_IDENTITY_NUMBERS:
                        violations.append(
                            {
                                "file": str(path),
                                "line": getattr(node, "lineno", 0),
                                "scope": scope,
                                "literal": val,
                            }
                        )
                    return

            if isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
                    if node.value not in ALLOWED_IDENTITY_NUMBERS:
                        violations.append(
                            {
                                "file": str(path),
                                "line": getattr(node, "lineno", 0),
                                "scope": scope,
                                "literal": node.value,
                            }
                        )
                return

            next_scope = scope
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                next_scope = f"{scope}.{node.name}" if scope else node.name
            for child in ast.iter_child_nodes(node):
                _visit(child, next_scope)

        _visit(tree, path.stem)
        return violations


class DomainAgnosticNamingGate:
    """Verifies filenames, Python AST symbols, and JSON config identifiers stay domain-agnostic."""

    def __init__(self, forbidden_tokens: tuple[str, ...]) -> None:
        self.forbidden_tokens = tuple(t.lower() for t in forbidden_tokens)

    @classmethod
    def from_grid(cls, grid: NodeGrid) -> "DomainAgnosticNamingGate":
        rules = grid.section("firewall_rules")
        tokens = [str(t) for t in rules["forbidden_domain_tokens"]]
        for b64_tok in rules.get("encoded_forbidden_domain_tokens_b64", []):
            tokens.append(base64.b64decode(str(b64_tok)).decode("utf-8"))
        return cls(tuple(tokens))

    def _match_forbidden(self, text: str) -> list[str]:
        lowered = text.lower()
        hits: list[str] = []
        for tok in self.forbidden_tokens:
            pattern = rf"(?:^|[^a-z0-9]){re.escape(tok)}(?:$|[^a-z0-9])"
            if re.search(pattern, lowered):
                hits.append(tok)
        return hits

    def scan_python_file(self, path: Path) -> list[dict[str, Any]]:
        violations: list[dict[str, Any]] = []
        name_hits = self._match_forbidden(path.stem)
        if name_hits:
            violations.append(
                {"file": str(path), "kind": "filename", "symbol": path.name, "tokens": name_hits}
            )
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            symbol = ""
            kind = ""
            if isinstance(node, ast.ClassDef):
                symbol = node.name
                kind = "class"
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                symbol = node.name
                kind = "function"
            if symbol:
                hits = self._match_forbidden(symbol)
                if hits:
                    violations.append(
                        {
                            "file": str(path),
                            "line": getattr(node, "lineno", 0),
                            "kind": kind,
                            "symbol": symbol,
                            "tokens": hits,
                        }
                    )
        return violations

    def scan_config_json(self, path: Path) -> list[dict[str, Any]]:
        violations: list[dict[str, Any]] = []
        name_hits = self._match_forbidden(path.stem)
        if name_hits:
            violations.append(
                {"file": str(path), "kind": "filename", "symbol": path.name, "tokens": name_hits}
            )
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            schema_id = str(data.get("schema_id", ""))
            id_hits = self._match_forbidden(schema_id)
            if id_hits:
                violations.append(
                    {
                        "file": str(path),
                        "kind": "schema_id",
                        "symbol": schema_id,
                        "tokens": id_hits,
                    }
                )
            for top_key in data.keys():
                key_hits = self._match_forbidden(str(top_key))
                if key_hits:
                    violations.append(
                        {
                            "file": str(path),
                            "kind": "top_key",
                            "symbol": str(top_key),
                            "tokens": key_hits,
                        }
                    )
        return violations


class UnicodeDashHygieneGate:
    """Verifies zero em, en, figure, or horizontal dashes and zero HTML dash entities."""

    def __init__(self, codepoints: tuple[int, ...], entity_parts: list[list[str]]) -> None:
        self.forbidden_chars = tuple(chr(cp) for cp in codepoints)
        self.forbidden_entities = tuple("".join(parts).lower() for parts in entity_parts)

    @classmethod
    def from_grid(cls, grid: NodeGrid) -> "UnicodeDashHygieneGate":
        rules = grid.section("firewall_rules")
        return cls(
            tuple(int(cp) for cp in rules["forbidden_dash_codepoints"]),
            list(rules["forbidden_html_dash_entity_parts"]),
        )

    def scan_text(self, text: str, label: str = "") -> list[dict[str, Any]]:
        violations: list[dict[str, Any]] = []
        for ch in self.forbidden_chars:
            if ch in text:
                violations.append(
                    {
                        "label": label,
                        "kind": "unicode_dash",
                        "codepoint": f"U+{ord(ch):04X}",
                        "count": text.count(ch),
                    }
                )
        lowered = text.lower()
        for ent in self.forbidden_entities:
            if ent in lowered:
                violations.append(
                    {
                        "label": label,
                        "kind": "html_dash_entity",
                        "entity": ent,
                        "count": lowered.count(ent),
                    }
                )
        return violations


class WordingHygieneGate:
    """Verifies zero banned wording patterns and zero sensitive credential mentions."""

    def __init__(self, wording_patterns: list[str], credential_specs: list[dict[str, str]]) -> None:
        self.wording_patterns = list(wording_patterns)
        self.credential_specs = list(credential_specs)

    @classmethod
    def from_grid(cls, grid: NodeGrid) -> "WordingHygieneGate":
        rules = grid.section("firewall_rules")
        return cls(
            list(rules["forbidden_wording_patterns"]),
            list(rules["credential_patterns"]),
        )

    def scan_text(self, text: str, label: str = "") -> list[dict[str, Any]]:
        violations: list[dict[str, Any]] = []
        lowered = text.lower()
        for pat in self.wording_patterns:
            if re.search(pat, lowered):
                violations.append({"label": label, "kind": "banned_wording", "pattern": pat})
        for spec in self.credential_specs:
            if re.search(spec["regex"], text, flags=re.IGNORECASE):
                violations.append(
                    {"label": label, "kind": "credential_or_sensitive_term", "rule_id": spec["id"]}
                )
        return violations
