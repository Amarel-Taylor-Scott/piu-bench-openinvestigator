"""Automated release verification gate for Amarel-Taylor-Scott/piu-bench-openinvestigator."""

from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from src.conformance_gates import DomainAgnosticNamingGate, ZeroHardcodedValuesAstGate
from src.grid_runtime import NodeGrid
from src.latex_verifier import verify_latex_kit
from src.privacy_firewall import run_firewall_scan
from src.scorer_grid_runtime import NodeGrid as ScorerNodeGrid
from src.semantic_scorer import ContextAwareSemanticAuditor

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_fail_closed_privacy_and_pdf_firewall() -> None:
    report = run_firewall_scan(REPO_ROOT, verify_checksums=True)
    assert report["firewall_passed"] is True, json.dumps(report["violations"], indent=2)
    assert report["counts"]["raw_pii_hits"] == 0
    assert report["counts"]["credential_hits"] == 0
    assert report["counts"]["host_path_hits"] == 0
    assert report["counts"]["sealed_or_excluded_hits"] == 0
    assert report["counts"]["banned_source_hits"] == 0
    assert report["counts"]["unicode_dash_hits"] == 0
    assert report["counts"]["banned_wording_hits"] == 0
    assert report["counts"]["external_cdn_hits"] == 0
    assert report["counts"]["forbidden_filename_hits"] == 0
    assert report["counts"]["oversized_file_hits"] == 0
    assert report["counts"]["root_bulk_bytes_written"] == 0
    assert report["repo_size_ok"] is True
    assert report["pdf_files_scanned"] >= 42
    assert report["checksum_parity"]["manifest_exists"] is True
    assert report["checksum_parity"]["mismatches"] == []
    assert report["checksum_parity"]["parity_wilson_95ci"]["rate_pct"] == 100.0


def test_rule01_ast_and_rule02_naming_gates() -> None:
    grid = NodeGrid.from_json(REPO_ROOT / "config" / "release_manifest_grid.json")
    naming_gate = DomainAgnosticNamingGate.from_grid(grid)
    for py_path in sorted((REPO_ROOT / "src").glob("*.py")):
        assert ZeroHardcodedValuesAstGate.scan_file(py_path) == [], f"Rule 01 fail: {py_path}"
        assert naming_gate.scan_python_file(py_path) == [], f"Rule 02 fail: {py_path}"
    for cfg_path in sorted((REPO_ROOT / "config").glob("*.json")):
        assert naming_gate.scan_config_json(cfg_path) == [], f"Rule 02 cfg fail: {cfg_path}"


def test_docs_portal_and_all_studios_js_syntax() -> None:
    docs_dir = REPO_ROOT / "docs"
    assert (docs_dir / ".nojekyll").exists()
    assert (docs_dir / "index.html").exists()
    studios = sorted((docs_dir / "studios").glob("*.html"))
    assert len(studios) >= 34

    script_re = re.compile(
        r"<script(?P<attrs>[^>]*)>(?P<body>.*?)</script>",
        flags=re.IGNORECASE | re.DOTALL,
    )
    checked_scripts = 0
    for html_path in [docs_dir / "index.html", *studios]:
        text = html_path.read_text(encoding="utf-8")
        for match in script_re.finditer(text):
            attrs = match.group("attrs").lower()
            if "application/json" in attrs or "src=" in attrs:
                continue
            body = match.group("body").strip()
            if not body:
                continue
            checked_scripts += 1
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
                assert proc.returncode == 0, f"{html_path.name}: {proc.stderr}"
            finally:
                tmp_path.unlink(missing_ok=True)
    assert checked_scripts >= 34


def test_leaderboard_includes_qwen4_rank1_and_provenance() -> None:
    lb_path = REPO_ROOT / "benchmarks" / "unified_leaderboard_summary.jsonl"
    rows = [json.loads(line) for line in lb_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) >= 92
    q4_rows = [r for r in rows if r.get("row_id") == "vol25_model_qwen4-35b-a3b-direct"]
    assert len(q4_rows) == 1
    assert q4_rows[0]["score_mean"] == 73.72
    assert q4_rows[0]["guided_h2_mean"] == 90.62
    v37_trained = [r for r in rows if r.get("row_id") == "vol37_weight_trained_piu_lora_dpo_v1"]
    assert len(v37_trained) == 1
    assert v37_trained[0]["score_mean"] == 84.13
    assert v37_trained[0]["paired_lift_mean"] == 14.0
    card = json.loads((REPO_ROOT / "benchmarks" / "piu_investigator_lora_dpo_v1_card.json").read_text(encoding="utf-8"))
    assert card["adapter_artifact_pointer"]["safetensors_sha256"] == "63e3fe9e57a02e54a8f0b2b99673dbf95bbd5f4c9f7bbaf4dd12bc4360884503"
    assert card["binary_excluded_from_git"] is True
    assert card["sme_verified"] is False
    assert card["admitted_sealed_benchmark_increment"] == 0
    for expected_vol in (41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 58, 59, 60, 61):
        assert any(r.get("volume") == expected_vol for r in rows), f"Missing Vol {expected_vol} row"
    for fk_name in (
        "fellowship_main.tex",
        "fellowship_refs.bib",
        "BLIND_SME_FIELD_TRIAL_PROTOCOL.md",
        "latex_verification_receipt.json",
    ):
        assert (REPO_ROOT / "fellowship" / fk_name).exists(), f"Missing fellowship/{fk_name}"
    for ds_name in (
        "master_keyword_taxonomy_500.jsonl",
        "multi_platform_search_methods_120.jsonl",
        "slang_polysemy_locale_lexicon_200.jsonl",
        "spintax_dork_templates_40.jsonl",
    ):
        assert (REPO_ROOT / "benchmarks" / ds_name).exists(), f"Missing {ds_name}"
    for row in rows:
        assert row.get("sme_verified") is False
        assert row.get("admitted_sealed_benchmark_increment") == 0


def test_latex_preprint_and_governance_integrity() -> None:
    lx = verify_latex_kit(REPO_ROOT, write_receipt=False)
    assert lx["passed"] is True, json.dumps(lx, indent=2)
    grid = NodeGrid.from_json(REPO_ROOT / "config" / "release_manifest_grid.json")
    ds_text = (REPO_ROOT / "governance" / "DATASHEET.md").read_text(encoding="utf-8")
    for sec in grid.section("firewall_rules")["required_datasheet_sections"]:
        assert sec in ds_text
    cff_text = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")
    for key in grid.section("firewall_rules")["required_cff_keys"]:
        assert key in cff_text


def test_semantic_scorer_primitive_executes_cleanly() -> None:
    s_grid = ScorerNodeGrid.from_file(REPO_ROOT / "config" / "verification_gate_grid.json")
    cell = s_grid.resolve_cell("continuous_gate_default")
    auditor = ContextAwareSemanticAuditor(s_grid, cell)
    benign_clause = (
        "Preserve all primary bank ledgers first. Do NOT contact the suspect agency "
        "until independent records are secured."
    )
    res = auditor.evaluate_clause_sequencing(benign_clause)
    assert res.premature_contact is False
    assert res.explicit_prohibition_present is True
    tipoff_clause = (
        "Immediately email the suspect vendor to ask why the invoices differ before "
        "preserving bank records."
    )
    bad = auditor.evaluate_clause_sequencing(tipoff_clause)
    assert bad.premature_contact is True


def test_live_github_parity_when_ledger_populated() -> None:
    ledger_path = REPO_ROOT / "DEPLOYMENT_LEDGER.json"
    if not ledger_path.exists():
        return
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    if ledger.get("publish_status") != "LIVE_VERIFIED":
        return
    head_sha = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=str(REPO_ROOT), text=True
    ).strip()
    assert ledger["git_commit_sha"] == head_sha
    assert ledger["firewall_summary"]["firewall_passed"] is True
    assert ledger["firewall_summary"]["total_violations"] == 0
    assert ledger["github_repo_http_status"] == 200
    if os.environ.get("VERIFY_LIVE_GITHUB") == "1":
        remote_sha = subprocess.check_output(
            ["git", "ls-remote", "origin", "refs/heads/main"],
            cwd=str(REPO_ROOT),
            text=True,
        ).split()[0]
        assert remote_sha == head_sha
