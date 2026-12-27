"""Deterministic LaTeX structural, brace, environment, BibTeX citation, and compiler verifier."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

from .conformance_gates import UnicodeDashHygieneGate
from .grid_runtime import NodeGrid, canonical_sha256, file_sha256, utc_now_iso, wilson_interval_95

_ENV_RE = re.compile(r"\\(begin|end)\{([A-Za-z0-9_*]+)\}")
_CITE_RE = re.compile(r"\\cite[a-zA-Z*]*\{([^}]+)\}")
_BIB_ENTRY_RE = re.compile(r"@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,")
_BIB_FIELD_RE = re.compile(r"\b(author|title|year)\s*=", flags=re.IGNORECASE)


def _strip_latex_comments(text: str) -> str:
    cleaned_lines: list[str] = []
    for line in text.splitlines():
        buf: list[str] = []
        escaped = False
        for ch in line:
            if ch == "%" and not escaped:
                break
            escaped = (ch == "\\") and not escaped
            buf.append(ch)
        cleaned_lines.append("".join(buf))
    return "\n".join(cleaned_lines)


def _check_brace_balance(clean_tex: str) -> dict[str, Any]:
    depth = 0
    min_depth = 0
    escaped = False
    for ch in clean_tex:
        if escaped:
            escaped = False
            continue
        if ch == "\\":
            escaped = True
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < min_depth:
                min_depth = depth
    return {
        "balanced": depth == 0 and min_depth == 0,
        "final_depth": depth,
        "min_depth": min_depth,
    }


def _check_environments(clean_tex: str) -> dict[str, Any]:
    stack: list[str] = []
    mismatches: list[str] = []
    env_count = 0
    for match in _ENV_RE.finditer(clean_tex):
        kind, env_name = match.groups()
        if kind == "begin":
            stack.append(env_name)
            env_count += 1
        else:
            if not stack or stack[-1] != env_name:
                mismatches.append(
                    f"unexpected_end:{env_name}_expected:{stack[-1] if stack else 'NONE'}"
                )
            else:
                stack.pop()
    for leftover in stack:
        mismatches.append(f"unclosed_begin:{leftover}")
    return {
        "matched": len(mismatches) == 0,
        "environment_pairs_checked": env_count,
        "mismatches": mismatches,
    }


def _parse_bibtex(bib_text: str) -> dict[str, dict[str, Any]]:
    entries: dict[str, dict[str, Any]] = {}
    matches = list(_BIB_ENTRY_RE.finditer(bib_text))
    for idx, match in enumerate(matches):
        entry_type, cite_key = match.groups()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(bib_text)
        body = bib_text[start:end]
        found_fields = {m.group(1).lower() for m in _BIB_FIELD_RE.finditer(body)}
        missing_fields = sorted({"author", "title", "year"} - found_fields)
        entries[cite_key.strip()] = {
            "entry_type": entry_type.lower(),
            "missing_required_fields": missing_fields,
        }
    return entries


def verify_latex_kit(bundle_root: Path, write_receipt: bool = True) -> dict[str, Any]:
    """Run strict LaTeX/BibTeX cross-reference linting and honest pdflatex availability probe."""
    grid = NodeGrid.from_json(bundle_root / "config" / "release_manifest_grid.json")
    cell = grid.resolve_cell()
    math_cfg = grid.section("math_constants")
    rules = grid.section("firewall_rules")
    chunk_bytes = int(math_cfg["sha256_chunk_bytes"])
    json_indent = int(math_cfg["json_indent"])

    tex_path = bundle_root / "latex" / "main.tex"
    bib_path = bundle_root / "latex" / "references.bib"
    root_bib_path = bundle_root / "bibtex.bib"

    tex_text = tex_path.read_text(encoding="utf-8")
    bib_text = bib_path.read_text(encoding="utf-8")
    clean_tex = _strip_latex_comments(tex_text)

    brace_info = _check_brace_balance(clean_tex)
    env_info = _check_environments(clean_tex)
    bib_entries = _parse_bibtex(bib_text)
    root_bib_entries = _parse_bibtex(root_bib_path.read_text(encoding="utf-8")) if root_bib_path.exists() else {}

    cited_keys: list[str] = []
    for m in _CITE_RE.finditer(clean_tex):
        for raw_k in m.group(1).split(","):
            k = raw_k.strip()
            if k:
                cited_keys.append(k)
    unique_cited = sorted(set(cited_keys))
    resolved_cited = [k for k in unique_cited if k in bib_entries]
    missing_cited = [k for k in unique_cited if k not in bib_entries]
    malformed_bib = [k for k, v in bib_entries.items() if v["missing_required_fields"]]

    req_tokens = list(rules["latex_required_tokens"])
    missing_tokens = [tok for tok in req_tokens if tok not in clean_tex]

    dash_gate = UnicodeDashHygieneGate.from_grid(grid)
    unicode_dashes = dash_gate.scan_text(tex_text, "latex/main.tex") + dash_gate.scan_text(
        bib_text, "latex/references.bib"
    )
    latex_dash_hits: list[dict[str, Any]] = []
    for pat in rules["latex_dash_patterns"]:
        cnt = clean_tex.count(str(pat))
        if cnt > 0:
            latex_dash_hits.append({"pattern": str(pat), "count": cnt})

    pdflatex_bin = shutil.which("pdflatex")
    xelatex_bin = shutil.which("xelatex")
    pdflatex_compiled: bool | None = None
    compiler_note = "pdflatex_not_installed_on_host_verified_via_strict_python_linter"
    if pdflatex_bin is not None:
        proc = subprocess.run(
            [pdflatex_bin, "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
            cwd=str(tex_path.parent),
            capture_output=True,
            text=True,
            check=False,
        )
        pdflatex_compiled = proc.returncode == 0
        compiler_note = "pdflatex_compiled_cleanly" if pdflatex_compiled else "pdflatex_compile_failed"

    passed = (
        brace_info["balanced"]
        and env_info["matched"]
        and len(missing_cited) == 0
        and len(malformed_bib) == 0
        and len(missing_tokens) == 0
        and len(unicode_dashes) == 0
        and len(latex_dash_hits) == 0
        and len(bib_entries) >= cell.get_int("min_verified_citations")
        and (pdflatex_compiled is None or pdflatex_compiled)
    )

    receipt: dict[str, Any] = {
        "schema_id": "urn:universal:latex-preprint-verification-receipt:v1",
        "generated_utc": utc_now_iso(),
        "measurement_label": "own test",
        "passed": passed,
        "pdflatex_available": pdflatex_bin is not None,
        "xelatex_available": xelatex_bin is not None,
        "pdflatex_compiled": pdflatex_compiled,
        "compiler_status_note": compiler_note,
        "tex_sha256": file_sha256(tex_path, chunk_bytes),
        "references_bib_sha256": file_sha256(bib_path, chunk_bytes),
        "brace_balance": brace_info,
        "environment_stack": env_info,
        "missing_required_directives": missing_tokens,
        "unicode_dash_violations": unicode_dashes,
        "latex_punctuation_dash_violations": latex_dash_hits,
        "citations": {
            "bib_entry_count": len(bib_entries),
            "root_bibtex_entry_count": len(root_bib_entries),
            "unique_cited_count": len(unique_cited),
            "resolved_cited_count": len(resolved_cited),
            "missing_cited_keys": missing_cited,
            "malformed_bib_keys": malformed_bib,
            "resolution_wilson_95ci": wilson_interval_95(
                len(resolved_cited), len(unique_cited), math_cfg
            ),
        },
    }
    receipt["receipt_canonical_sha256"] = canonical_sha256(receipt)

    if write_receipt:
        out_path = bundle_root / "exports" / "latex_verification_receipt.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps(receipt, indent=json_indent, sort_keys=True, ensure_ascii=True) + "\n",
            encoding="utf-8",
        )
    return receipt


if __name__ == "__main__":
    root_dir = Path(__file__).resolve().parent.parent
    report = verify_latex_kit(root_dir, write_receipt=True)
    indent_val = int(
        NodeGrid.from_json(root_dir / "config/release_manifest_grid.json").section("math_constants")[
            "json_indent"
        ]
    )
    print(json.dumps(report, indent=indent_val))
    sys.exit(0 if report["passed"] else 1)
