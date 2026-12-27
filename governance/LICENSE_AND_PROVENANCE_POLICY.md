# Licensing, Provenance, and Ethical Governance Policy (v1.1)

**Status:** Public Open-Science Release Policy (`Amarel-Taylor-Scott/piu-bench-openinvestigator`, 2026-12-26).

---

## 1. Dual-Licensing Structure

| Asset Class | License | Covered Paths |
| :--- | :--- | :--- |
| Software, Scorers, Firewall, Linters, Studios, Grids & Tests | **Apache-2.0** | `src/*.py`, `scripts/*.py`, `tests/*.py`, `REPRODUCE.sh`, `config/*.json`, `docs/**` |
| Synthetic Research Schemas, Aggregate Receipts, Governance Docs, LaTeX & Papers | **CC-BY-4.0** | `README.md`, `CITATION.cff`, `bibtex.bib`, `governance/*.md`, `latex/*`, `benchmarks/*`, `papers/**` |
| External Public Legal Transcript Archives (Pointer-Only) | **Upstream Source Licenses Preserved Per Source** | Referenced strictly via `benchmarks/external_offload_manifest.json` (`0` bulk bytes redistributed) |

### Upstream Public Archive License Attribution Matrix (`recorded`, Vol 20)
1. `biglam/old_bailey_proceedings`: `CC-BY-NC-SA-4.0 / Public Historical Archive` (197,742 unique records). Zero raw Old Bailey text is redistributed here; only cryptographic pointers and aggregate statistics.
2. `alea-institute/kl3m-data-pacer-docs`: `CC-BY-4.0 / Public Domain Federal Court Filings` (94,093 unique records).
3. `alea-institute/freelaw-oral-argument-transcripts`: `Public Domain / CC-BY-4.0` (73,482 unique records).
4. `wildphoton/courtlistener_opinions`: `Public Domain` (58,239 unique records).
5. `pile-of-law/pile-of-law` (SCOTUS Oral Arguments): `Public Domain / CC-BY-NC-SA-4.0` (9,682 unique records).
6. `pile-of-law/pile-of-law` (OIG Investigative Reports): `Public Domain U.S. Government Works` (8,900 unique records).
7. `pile-of-law/pile-of-law` (NLRB Administrative Hearings): `Public Domain U.S. Government Works` (7,670 unique records).
8. `khaihernlow/congressional-hearings`: `Public Domain U.S. Government Works` (1,462 unique records).

---

## 2. Hard Provenance Firewall (Sealed vs. Synthetic Research Derivatives)

1. **Zero Sealed Benchmark Contamination:** Every record packaged inside `benchmarks/`, `papers/`, and `docs/studios/` is derived strictly from synthetic research suites or open public-domain records and carries `"sme_verified": false` and `"admitted_sealed_benchmark_increment": 0`.
2. **Strict Exclusions Enforced Mechanically:** Sealed evaluation partitions, private intake folders, and Volumes `01` through `10` are permanently excluded from this public repository.
3. **Traceable Lineage & Honest Labels:** Every quantitative figure carries an explicit measurement label (`measured live`, `recorded`, `own test`, or `modeled`), exact Wilson 95% CIs for proportions, and 5,000-resample bootstrap 95% CIs for means.

---

## 3. Prohibited Uses and Ethical Safeguards

1. **Strict Prohibition on Re-Identification:** Users MUST NOT attempt to re-identify anonymized or pseudonymized individuals, witnesses, or private complainants.
2. **Strict Prohibition on Non-Consensual Scraping and Automated Outreach:** Connector schemas (Vol 21) target lawful public-record lookup and human-approved draft outreach (`outbox_total_executions: 0`). Bypassing access controls, paywalls, anti-bot challenges, or sending unsolicited automated messages is strictly prohibited.
3. **Fail-Closed Pre-Publish Audit:** Every release commit MUST pass `python3 scripts/pre_publish_firewall.py` with `0` raw PII hits, `0` credential hits, `0` host-path leaks, `0` sealed benchmark leaks, `0` forbidden Unicode dashes, `0` external CDNs, `0` Rule-01/Rule-02 violations, and `100.0%` SHA-256 checksum parity across `SHA256SUMS.txt`.
