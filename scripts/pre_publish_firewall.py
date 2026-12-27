#!/usr/bin/env python3
"""Mandatory fail-closed pre-publish firewall scanner for public GitHub release."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.conformance_gates import DomainAgnosticNamingGate, ZeroHardcodedValuesAstGate
from src.grid_runtime import NodeGrid
from src.latex_verifier import verify_latex_kit
from src.privacy_firewall import build_checksum_manifest, run_firewall_scan

_SCRIPT_TAG_RE = re.compile(
    r"<script(?P<attrs>[^>]*)>(?P<body>.*?)</script>",
    flags=re.IGNORECASE | re.DOTALL,
)


def _check_html_js_syntax(repo_root: Path) -> dict[str, Any]:
    html_files = sorted((repo_root / "docs").rglob("*.html"))
    checked = 0
    failures: list[dict[str, Any]] = []
    for html_path in html_files:
        rel = html_path.relative_to(repo_root).as_posix()
        text = html_path.read_text(encoding="utf-8")
        for idx, match in enumerate(_SCRIPT_TAG_RE.finditer(text)):
            attrs = match.group("attrs").lower()
            if "application/json" in attrs or "src=" in attrs:
                continue
            body = match.group("body").strip()
            if not body:
                continue
            checked += 1
            with tempfile.NamedTemporaryFile(
                mode="w", suffix=".js", delete=False, encoding="utf-8"
            ) as tmp:
                tmp.write(body)
                tmp_path = Path(tmp.name)
            try:
                proc = subprocess.run(
                    ["node", "--check", str(tmp_path)],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                if proc.returncode != 0:
                    failures.append(
                        {
                            "file": rel,
                            "script_index": idx,
                            "stderr": proc.stderr.strip(),
                        }
                    )
            finally:
                tmp_path.unlink(missing_ok=True)
    return {
        "html_files_checked": len(html_files),
        "inline_scripts_checked": checked,
        "failures": failures,
        "passed": len(failures) == 0,
    }


def _check_code_gates(repo_root: Path, grid: NodeGrid) -> dict[str, Any]:
    naming_gate = DomainAgnosticNamingGate.from_grid(grid)
    ast_violations: list[dict[str, Any]] = []
    naming_violations: list[dict[str, Any]] = []
    for py_path in sorted((repo_root / "src").glob("*.py")):
        ast_violations.extend(ZeroHardcodedValuesAstGate.scan_file(py_path))
        naming_violations.extend(naming_gate.scan_python_file(py_path))
    for cfg_path in sorted((repo_root / "config").glob("*.json")):
        naming_violations.extend(naming_gate.scan_config_json(cfg_path))
    return {
        "ast_violations": ast_violations,
        "naming_violations": naming_violations,
        "passed": len(ast_violations) == 0 and len(naming_violations) == 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Fail-closed pre-publish repository firewall.")
    parser.add_argument(
        "--rebuild-checksums",
        action="store_true",
        help="Rebuild SHA256SUMS.txt before verifying parity.",
    )
    parser.add_argument(
        "--skip-checksums",
        action="store_true",
        help="Skip SHA256SUMS.txt parity check during staging.",
    )
    args = parser.parse_args()

    grid = NodeGrid.from_json(REPO_ROOT / "config" / "release_manifest_grid.json")
    indent_val = int(grid.section("math_constants")["json_indent"])

    if args.rebuild_checksums:
        build_checksum_manifest(REPO_ROOT, grid)

    fw = run_firewall_scan(REPO_ROOT, verify_checksums=not args.skip_checksums)
    js_check = _check_html_js_syntax(REPO_ROOT)
    code_gates = _check_code_gates(REPO_ROOT, grid)
    latex_check = verify_latex_kit(REPO_ROOT, write_receipt=False)

    all_passed = (
        fw["firewall_passed"]
        and js_check["passed"]
        and code_gates["passed"]
        and latex_check["passed"]
    )
    summary = {
        "all_gates_passed": all_passed,
        "firewall": fw,
        "html_js_syntax": js_check,
        "code_gates": code_gates,
        "latex_verification": latex_check,
    }
    print(json.dumps(summary, indent=indent_val, sort_keys=True))
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
