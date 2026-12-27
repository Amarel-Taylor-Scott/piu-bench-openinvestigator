"""Deterministic public-release privacy, provenance, PDF text, dash, CDN, size, and SHA-256 firewall."""

from __future__ import annotations

import base64
import json
import re
import sys
from pathlib import Path
from typing import Any

from .conformance_gates import UnicodeDashHygieneGate, WordingHygieneGate
from .grid_runtime import (
    NodeGrid,
    canonical_sha256,
    file_sha256,
    utc_now_iso,
    wilson_interval_95,
)


def _iter_repo_files(repo_root: Path, skip_dirs: set[str]) -> list[Path]:
    files: list[Path] = []
    for path in sorted(repo_root.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(repo_root).parts
        if any(part in skip_dirs for part in rel_parts):
            continue
        files.append(path)
    return files


def _extract_pdf_text(pdf_path: Path) -> str:
    import fitz  # PyMuPDF

    doc = fitz.open(str(pdf_path))
    try:
        return "\n".join(page.get_text("text") for page in doc)
    finally:
        doc.close()


def build_checksum_manifest(repo_root: Path, grid: NodeGrid) -> dict[str, Any]:
    """Generate deterministic SHA256SUMS.txt across all published repository files."""
    math_cfg = grid.section("math_constants")
    rules = grid.section("firewall_rules")
    chunk_bytes = int(math_cfg["sha256_chunk_bytes"])
    skip_dirs = set(str(d) for d in rules["skip_dir_names"])
    excluded = set(str(p) for p in rules["checksum_excluded_relative_paths"])

    lines: list[str] = []
    for path in _iter_repo_files(repo_root, skip_dirs):
        rel = path.relative_to(repo_root).as_posix()
        if rel in excluded or path.name.startswith("."):
            continue
        digest = file_sha256(path, chunk_bytes)
        lines.append(f"{digest}  {rel}")

    sums_path = repo_root / "SHA256SUMS.txt"
    sums_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "manifest_path": "SHA256SUMS.txt",
        "entry_count": len(lines),
        "manifest_sha256": file_sha256(sums_path, chunk_bytes),
    }


def verify_checksum_manifest(repo_root: Path, grid: NodeGrid) -> dict[str, Any]:
    """Verify 100% SHA-256 parity for every file listed in SHA256SUMS.txt."""
    math_cfg = grid.section("math_constants")
    chunk_bytes = int(math_cfg["sha256_chunk_bytes"])
    hex_len = int(math_cfg["sha256_full_hex_len"])
    sums_path = repo_root / "SHA256SUMS.txt"
    if not sums_path.exists():
        return {
            "manifest_exists": False,
            "total_entries": 0,
            "matched_entries": 0,
            "mismatches": [{"reason": "missing_sha256sums_file"}],
            "parity_wilson_95ci": wilson_interval_95(0, 0, math_cfg),
        }
    total = 0
    matched = 0
    mismatches: list[dict[str, Any]] = []
    for raw_line in sums_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        parts = line.split(None, 1)
        if len(parts) <= 1 or len(parts[0]) != hex_len:
            mismatches.append({"line": line, "reason": "malformed_checksum_entry"})
            total += 1
            continue
        expected_hex, rel_str = parts[0], parts[1].strip()
        total += 1
        target = repo_root / rel_str
        if not target.exists():
            mismatches.append({"file": rel_str, "reason": "missing_file"})
            continue
        actual_hex = file_sha256(target, chunk_bytes)
        if actual_hex != expected_hex:
            mismatches.append(
                {
                    "file": rel_str,
                    "reason": "sha256_mismatch",
                    "expected": expected_hex,
                    "actual": actual_hex,
                }
            )
        else:
            matched += 1
    return {
        "manifest_exists": True,
        "manifest_sha256": file_sha256(sums_path, chunk_bytes),
        "total_entries": total,
        "matched_entries": matched,
        "mismatches": mismatches,
        "parity_wilson_95ci": wilson_interval_95(matched, total, math_cfg),
    }


def _decode_b64_tokens(encoded_list: list[str]) -> list[str]:
    return [base64.b64decode(str(item)).decode("utf-8") for item in encoded_list]


def _scan_payload_text(
    text: str,
    rel: str,
    pii_specs: list[dict[str, str]],
    host_specs: list[dict[str, str]],
    sealed_specs: list[dict[str, str]],
    banned_source_tokens: list[str],
    cdn_specs: list[dict[str, str]],
    dash_gate: UnicodeDashHygieneGate,
    wording_gate: WordingHygieneGate,
    is_html_in_docs: bool,
    check_dashes: bool,
) -> dict[str, list[dict[str, Any]]]:
    pii_hits: list[dict[str, Any]] = []
    cred_hits: list[dict[str, Any]] = []
    host_hits: list[dict[str, Any]] = []
    sealed_hits: list[dict[str, Any]] = []
    banned_source_hits: list[dict[str, Any]] = []
    dash_hits: list[dict[str, Any]] = []
    wording_hits: list[dict[str, Any]] = []
    cdn_hits: list[dict[str, Any]] = []

    for spec in pii_specs:
        matches = re.findall(spec["regex"], text)
        if matches:
            pii_hits.append(
                {
                    "file": rel,
                    "rule_id": spec["id"],
                    "match_count": len(matches),
                    "sample": str(matches[0]),
                }
            )

    for spec in host_specs:
        matches = re.findall(spec["regex"], text, flags=re.IGNORECASE)
        if matches:
            host_hits.append(
                {
                    "file": rel,
                    "rule_id": spec["id"],
                    "match_count": len(matches),
                }
            )

    for spec in sealed_specs:
        if re.search(spec["regex"], text, flags=re.IGNORECASE):
            sealed_hits.append({"file": rel, "rule_id": spec["id"]})

    lowered_text = text.lower()
    for tok_idx, tok in enumerate(banned_source_tokens):
        cnt = lowered_text.count(tok.lower())
        if cnt > 0:
            banned_source_hits.append(
                {
                    "file": rel,
                    "rule_id": f"banned_source_token_{tok_idx}",
                    "match_count": cnt,
                }
            )

    w_viols = wording_gate.scan_text(text, label=rel)
    for viol in w_viols:
        if viol["kind"] == "credential_or_sensitive_term":
            cred_hits.append(viol)
        else:
            wording_hits.append(viol)

    if check_dashes:
        dash_hits.extend(dash_gate.scan_text(text, label=rel))

    if is_html_in_docs:
        for spec in cdn_specs:
            if re.search(spec["regex"], text, flags=re.IGNORECASE):
                cdn_hits.append({"file": rel, "rule_id": spec["id"]})

    return {
        "pii": pii_hits,
        "credentials": cred_hits,
        "host_paths": host_hits,
        "sealed_leaks": sealed_hits,
        "banned_sources": banned_source_hits,
        "dashes": dash_hits,
        "wording": wording_hits,
        "cdn": cdn_hits,
    }


def run_firewall_scan(
    repo_root: Path,
    verify_checksums: bool = True,
) -> dict[str, Any]:
    """Fail-closed scan of 100% of repository text files, PDFs, filenames, sizes, and SHA-256 parity."""
    grid = NodeGrid.from_json(repo_root / "config" / "release_manifest_grid.json")
    cell = grid.resolve_cell()
    math_cfg = grid.section("math_constants")
    rules = grid.section("firewall_rules")

    text_exts = set(str(e).lower() for e in rules["scan_extensions"])
    pdf_exts = set(str(e).lower() for e in rules["pdf_extensions"])
    skip_dirs = set(str(d) for d in rules["skip_dir_names"])

    dash_gate = UnicodeDashHygieneGate.from_grid(grid)
    wording_gate = WordingHygieneGate.from_grid(grid)
    pii_specs = list(rules["pii_patterns"])
    host_specs = list(rules["host_path_patterns"])
    sealed_specs = list(rules["sealed_leak_patterns"])
    banned_source_tokens = _decode_b64_tokens(list(rules.get("encoded_banned_source_tokens_b64", [])))
    cdn_specs = list(rules["external_cdn_patterns"])
    bad_name_res = [re.compile(p, flags=re.IGNORECASE) for p in rules["forbidden_filename_patterns"]]
    for prefix in _decode_b64_tokens(list(rules.get("encoded_forbidden_filename_prefixes_b64", []))):
        bad_name_res.append(re.compile(f"^{re.escape(prefix)}", flags=re.IGNORECASE))

    max_file_bytes = cell.get_int("max_single_file_bytes")
    max_repo_bytes = cell.get_int("max_total_repo_bytes")

    all_files = _iter_repo_files(repo_root, skip_dirs)
    total_repo_bytes = 0
    text_scanned = 0
    pdf_scanned = 0
    clean_files = 0

    agg: dict[str, list[dict[str, Any]]] = {
        "pii": [],
        "credentials": [],
        "host_paths": [],
        "sealed_leaks": [],
        "banned_sources": [],
        "dashes": [],
        "wording": [],
        "cdn": [],
        "forbidden_filenames": [],
        "oversized_files": [],
    }

    for path in all_files:
        rel = path.relative_to(repo_root).as_posix()
        size_b = path.stat().st_size
        total_repo_bytes += size_b
        file_dirty = False

        if size_b > max_file_bytes:
            file_dirty = True
            agg["oversized_files"].append(
                {"file": rel, "bytes": size_b, "limit_bytes": max_file_bytes}
            )

        for rx in bad_name_res:
            if rx.search(path.name):
                file_dirty = True
                agg["forbidden_filenames"].append({"file": rel, "pattern": "forbidden_filename_rule"})
        lowered_name = path.name.lower()
        for tok_idx, tok in enumerate(banned_source_tokens):
            if tok.lower() in lowered_name:
                file_dirty = True
                agg["banned_sources"].append(
                    {"file": rel, "rule_id": f"banned_source_filename_{tok_idx}", "match_count": 1}
                )

        suffix = path.suffix.lower()
        is_self_grid = rel == "config/release_manifest_grid.json"
        if suffix in text_exts:
            text_scanned += 1
            text = path.read_text(encoding="utf-8")
            if not is_self_grid:
                res = _scan_payload_text(
                    text=text,
                    rel=rel,
                    pii_specs=pii_specs,
                    host_specs=host_specs,
                    sealed_specs=sealed_specs,
                    banned_source_tokens=banned_source_tokens,
                    cdn_specs=cdn_specs,
                    dash_gate=dash_gate,
                    wording_gate=wording_gate,
                    is_html_in_docs=rel.startswith("docs/") and suffix == ".html",
                    check_dashes=True,
                )
                for key, hits in res.items():
                    if hits:
                        file_dirty = True
                        agg[key].extend(hits)
            else:
                d_hits = dash_gate.scan_text(text, label=rel)
                if d_hits:
                    file_dirty = True
                    agg["dashes"].extend(d_hits)
                lowered_grid = text.lower()
                for tok_idx, tok in enumerate(banned_source_tokens):
                    cnt = lowered_grid.count(tok.lower())
                    if cnt > 0:
                        file_dirty = True
                        agg["banned_sources"].append(
                            {
                                "file": rel,
                                "rule_id": f"banned_source_token_{tok_idx}",
                                "match_count": cnt,
                            }
                        )
        elif suffix in pdf_exts:
            pdf_scanned += 1
            pdf_text = _extract_pdf_text(path)
            res = _scan_payload_text(
                text=pdf_text,
                rel=rel,
                pii_specs=pii_specs,
                host_specs=host_specs,
                sealed_specs=sealed_specs,
                banned_source_tokens=banned_source_tokens,
                cdn_specs=cdn_specs,
                dash_gate=dash_gate,
                wording_gate=wording_gate,
                is_html_in_docs=False,
                check_dashes=True,
            )
            for key, hits in res.items():
                if hits:
                    file_dirty = True
                    agg[key].extend(hits)

        if not file_dirty:
            clean_files += 1

    offload_path = repo_root / "benchmarks" / "external_offload_manifest.json"
    root_bulk_bytes = 0
    if offload_path.exists():
        offload_obj = json.loads(offload_path.read_text(encoding="utf-8"))
        root_bulk_bytes = int(offload_obj.get("root_bulk_bytes_written", 0))
        if root_bulk_bytes > cell.get_int("max_allowed_root_bulk_bytes"):
            agg["sealed_leaks"].append(
                {
                    "file": "benchmarks/external_offload_manifest.json",
                    "rule_id": "root_bulk_bytes_exceeded",
                    "value": root_bulk_bytes,
                }
            )

    repo_size_ok = total_repo_bytes <= max_repo_bytes
    checksum_report = (
        verify_checksum_manifest(repo_root, grid)
        if verify_checksums
        else {
            "manifest_exists": False,
            "total_entries": 0,
            "matched_entries": 0,
            "mismatches": [],
            "parity_wilson_95ci": wilson_interval_95(0, 0, math_cfg),
        }
    )

    checksum_ok = (not verify_checksums) or (
        checksum_report["manifest_exists"]
        and len(checksum_report["mismatches"]) == 0
        and float(checksum_report["parity_wilson_95ci"]["rate_pct"])
        >= cell.get_float("min_checksum_parity_pct")
    )

    passed = (
        len(agg["pii"]) <= cell.get_int("max_allowed_pii_hits")
        and len(agg["credentials"]) <= cell.get_int("max_allowed_credential_hits")
        and len(agg["host_paths"]) <= cell.get_int("max_allowed_host_path_hits")
        and len(agg["sealed_leaks"]) <= cell.get_int("max_allowed_sealed_increment")
        and len(agg["banned_sources"]) == 0
        and len(agg["dashes"]) == 0
        and len(agg["wording"]) == 0
        and len(agg["cdn"]) == 0
        and len(agg["forbidden_filenames"]) == 0
        and len(agg["oversized_files"]) == 0
        and repo_size_ok
        and checksum_ok
    )

    receipt: dict[str, Any] = {
        "schema_id": "urn:universal:public-release-firewall-receipt:v1",
        "generated_utc": utc_now_iso(),
        "measurement_label": "own test",
        "provenance_class": "marked_research_derivative_not_sealed_benchmark",
        "sme_verified": False,
        "admitted_sealed_benchmark_increment": 0,
        "firewall_passed": passed,
        "total_files_scanned": len(all_files),
        "text_files_scanned": text_scanned,
        "pdf_files_scanned": pdf_scanned,
        "clean_files_count": clean_files,
        "clean_file_wilson_95ci": wilson_interval_95(clean_files, len(all_files), math_cfg),
        "total_repo_bytes": total_repo_bytes,
        "max_total_repo_bytes": max_repo_bytes,
        "repo_size_ok": repo_size_ok,
        "counts": {
            "raw_pii_hits": len(agg["pii"]),
            "credential_hits": len(agg["credentials"]),
            "host_path_hits": len(agg["host_paths"]),
            "sealed_or_excluded_hits": len(agg["sealed_leaks"]),
            "banned_source_hits": len(agg["banned_sources"]),
            "unicode_dash_hits": len(agg["dashes"]),
            "banned_wording_hits": len(agg["wording"]),
            "external_cdn_hits": len(agg["cdn"]),
            "forbidden_filename_hits": len(agg["forbidden_filenames"]),
            "oversized_file_hits": len(agg["oversized_files"]),
            "root_bulk_bytes_written": root_bulk_bytes,
        },
        "violations": agg,
        "checksum_parity": checksum_report,
    }
    receipt["receipt_canonical_sha256"] = canonical_sha256(receipt)
    return receipt


if __name__ == "__main__":
    root_dir = Path(__file__).resolve().parent.parent
    report = run_firewall_scan(root_dir, verify_checksums=True)
    indent_val = int(
        NodeGrid.from_json(root_dir / "config/release_manifest_grid.json").section("math_constants")[
            "json_indent"
        ]
    )
    print(json.dumps(report, indent=indent_val))
    sys.exit(0 if report["firewall_passed"] else 1)
