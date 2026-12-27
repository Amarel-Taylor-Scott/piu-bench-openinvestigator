#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$REPO_ROOT"

echo "========================================================================"
echo "PIU-Bench & OpenInvestigator Public Open-Science Release (v1.1)"
echo "1-Command Offline Reproducibility & Firewall Audit (\$0.00 spend)"
echo "========================================================================"

echo "[1/3] Verifying byte-exact SHA-256 checksums in SHA256SUMS.txt..."
sha256sum -c SHA256SUMS.txt >/dev/null
CHECKSUM_COUNT="$(wc -l < SHA256SUMS.txt | tr -d ' ')"
echo "      PASS: ${CHECKSUM_COUNT}/${CHECKSUM_COUNT} files matched SHA-256 byte-for-byte."

echo "[2/3] Running Fail-Closed Pre-Publish Firewall (Text + PyMuPDF PDFs + JS + AST + LaTeX)..."
python3 scripts/pre_publish_firewall.py >/dev/null
echo "      PASS: 0 PII, 0 credentials, 0 host paths, 0 sealed leaks, 0 Unicode dashes, 0 CDNs."

echo "[3/3] Running Full Automated pytest Verification Suite..."
python3 -m pytest -q tests/test_github_release.py

echo ""
echo "ALL OFFLINE REPRODUCIBILITY & FIREWALL GATES PASSED (\$0.00 SPEND)."
