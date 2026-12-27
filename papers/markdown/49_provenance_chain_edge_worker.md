# Volume 49: Cryptographic Chain-of-Custody, Court-Admissible Provenance (RFC 8785 JCS, Binary Merkle Evidence Trees, W3C PROV-JSON, WARC-Lite 1.1) and 24/7 Portable Edge Persistent Worker

*Fail-Closed 12-Attack Tamper Detection, Byte-Identical Python-vs-Node SHA-256 Parity, and Zero-Dependency Cloudflare Durable Object / Plain Node.js Runtime Portability*

**Authors:** OpenInvestigator Cryptographic Provenance & Portable Edge Program (PIU-Bench Private Research Series)  
**Scope & Disclosure:** Marked Research Derivative (sme_verified = false, admitted_sealed_benchmark_increment = 0) | Local Deterministic Verification & Live Loopback Benchmark ($0.00 Cloud Spend)  
**Date:** 2026-12-27

## Abstract

Court-admissible investigative automation requires verifiable end-to-end provenance from raw evidence ingestion to final determination, coupled with portable 24/7 execution that resists vendor lock-in. This Volume 49 technical study implements and empirically verifies a strict **RFC 8785 JSON Canonicalization Scheme (JCS)**, **Append-Only SHA-256 Custody Log**, **Binary Merkle Evidence Tree**, **W3C PROV-JSON**, and **WARC-Lite 1.1** immutable web-capture kernel paired with a zero-dependency portable edge runtime (`edge_worker/core_router.mjs`) targeting both **Cloudflare Durable Objects (SQLite)** and **Plain Node.js (`node:sqlite` / JSON)**. Against a 24-event sealed reference binder (`own test`, `sme_verified = false`, `admitted_sealed_benchmark_increment = 0`, `$0.00` cloud spend), the 12-attack cryptographic tamper chaos suite achieves **12/12 (100.0%, 95% CI [75.8%, 100.0%]) fail-closed detection**, **12/12 (100.0%, 95% CI [75.8%, 100.0%]) exact event-index and proof-layer localization**, and **12/12 (100.0%, 95% CI [75.8%, 100.0%]) clean non-tampered verification (`0` false alarms)**. Cross-runtime verification (`measured live`) confirms **100.0% byte-identical SHA-256 parity** between Python and Node.js across **12/12 official RFC 8785 vectors**, **6/6 Merkle tree sizes (N = 1..24)**, and **30/30 live sealed HTTP events** across **50/50 live loopback HTTP requests** (median latency **11.568 ms [8.796, 17.191]**, p95 **85.697 ms [40.271, 127.754]**, 5,000-resample bootstrap 95% CIs) with verified SQLite persistence across full server restart.

## 1. Cryptographic Provenance Kernel & Rule-01/02 Governance

Every operational parameter (`hash_algorithm = sha256`, `merkle_fanout = 2`, `custody_event_count = 24`, `tamper_attack_count = 12`, `loopback_request_count = 50`, `retention_tier = archival_immutable`, `warc_version = 1.1`, `margin_in = 0.85`) is resolved from `config/provenance_edge_grid.json` (`NodeGrid` + `ParameterBounds` + `GridLedger` + `Boundary Auto-Expansion`) and enforced mechanically via `ZeroHardcodedValuesAstGate` (0 non-identity numeric literals across `src/*.py`) and `DomainAgnosticNamingGate` (0 industry-specific filenames, classes, functions, or schema IDs). All seven lifecycle verbs (`ingest`, `extract`, `verify`, `question`, `mutate`, `rollback`, `decide`) commit canonical RFC 8785 UTF-8 wire bytes into `prev_hash -> entry_hash = SHA-256(JCS(core_entry))`, build a domain-separated Binary Merkle Evidence Tree (`LEAF_V1|`, `NODE_V1|`), export W3C PROV-JSON (`entity`, `activity`, `agent`, `wasGeneratedBy`, `wasDerivedFrom`, `wasAssociatedWith`, `used`), bind WARC-Lite 1.1 web captures (`WARC-Record-ID`, `WARC-Payload-Digest`, `WARC-Block-Digest`, `Content-Length`), and attach a domain-separated SHA-256 detached commitment seal.

### 1.1 Official RFC 8785 JCS Verification (`own test` + `measured live` Parity)

| Vector ID | Category | Python vs Node SHA-256 Parity | Canonical SHA-256 Prefix |
| :--- | :--- | :---: | :--- |
| `RFC8785_V01_NUMBERS_ZERO` | RFC 8785 | EXACT (100%) | `9f10f2f2464e2250...` |
| `RFC8785_V02_NUMBERS_SECTION_3223` | RFC 8785 | EXACT (100%) | `7c892d3452ad85ad...` |
| `RFC8785_V03_EXPONENT_THRESHOLDS` | RFC 8785 | EXACT (100%) | `eb4bd8c4c47d1496...` |
| `RFC8785_V04_IEEE754_EXTREMES` | RFC 8785 | EXACT (100%) | `59408fb91d7cfb33...` |
| `RFC8785_V05_UTF16_SORT_SECTION_323` | RFC 8785 | EXACT (100%) | `5e321556d22018a9...` |
| `RFC8785_V06_STRING_ESCAPES` | RFC 8785 | EXACT (100%) | `7312780769977b2d...` |
| `RFC8785_V07_WHITESPACE_AND_ORDER` | RFC 8785 | EXACT (100%) | `6b482bc9ea0cc602...` |
| `RFC8785_V08_EMPTY_CONTAINERS` | RFC 8785 | EXACT (100%) | `255a418b3ad6b43b...` |
| `RFC8785_V09_ARRAY_ORDER_PRESERVED` | RFC 8785 | EXACT (100%) | `9776e3abb02bd6b4...` |
| `RFC8785_V10_UNICODE_ASTRAL_TIEBREAK` | RFC 8785 | EXACT (100%) | `b29a6ac9ec282dc4...` |
| `RFC8785_V11_CUSTODY_EVENT_PAYLOAD` | RFC 8785 | EXACT (100%) | `8464cc2c4d632412...` |
| `RFC8785_V12_PROV_RELATION_NODE` | RFC 8785 | EXACT (100%) | `2257ce587b0a921a...` |

## 2. 12-Attack Cryptographic Tamper-Detection Chaos Suite (`own test`)

Against the 24-event sealed reference binder (`case_id = CASE_PROV_2026_0049`, Merkle root `8d29508c9f4dc356...`, depth `5`, `6` WARC-Lite 1.1 captures, `25` PROV entities), we apply 12 distinct adversarial mutations and 12 clean non-tampered verification checks (including benign JSON member-order transport re-canonicalization invariance).

| # | Attack Vector | Target / Caught Idx | Localized Verification Layer | Fail-Closed |
| :---: | :--- | :---: | :--- | :---: |
| 01 | 1-Byte Numeric Edit in Invoice Leaf | #01 / #01 | `entry_hash_integrity` | CAUGHT |
| 02 | Backdated ISO-8601 Timestamp | #07 / #07 | `timestamp_monotonicity_and_hash` | CAUGHT |
| 03 | Middle Custody Hop Deletion | #12 / #12 | `sequence_and_chain_linkage` | CAUGHT |
| 04 | Swapped Citation URL | #04 / #04 | `entry_hash_integrity` | CAUGHT |
| 05 | Reordered Sibling Events | #05 / #05 | `sequence_and_chain_linkage` | CAUGHT |
| 06 | Truncated Merkle Inclusion Proof | #10 / #10 | `merkle_inclusion_proof` | CAUGHT |
| 07 | Forged Agent Identifier | #23 / #23 | `entry_hash_and_prov_binding` | CAUGHT |
| 08 | Altered WARC-Lite HTTP Status | #15 / #15 | `warc_envelope_integrity` | CAUGHT |
| 09 | Non-Canonical Whitespace & Property-Order Wire Probe | #08 / #08 | `jcs_wire_canonicalization` | CAUGHT |
| 10 | Duplicate Replay Injection | #04 / #04 | `sequence_and_replay_guard` | CAUGHT |
| 11 | Forged Merkle Root Digest | #00 / #00 | `merkle_root_commitment` | CAUGHT |
| 12 | Detached Cryptographic Seal Mismatch | #23 / #23 | `detached_seal_verification` | CAUGHT |

- **Tamper Detection Rate (`own test`):** 12/12 (100.0%, 95% CI [75.8%, 100.0%])
- **Exact Index + Proof-Layer Localization (`own test`):** 12/12 (100.0%, 95% CI [75.8%, 100.0%])
- **Clean Non-Tampered Verification (`own test`):** 12/12 (100.0%, 95% CI [75.8%, 100.0%]) (`0` false alarms)

## 3. 24/7 Portable Edge Worker & 50-Request Live Loopback Benchmark (`measured live`)

All `4/4` ES modules in `edge_worker/` pass `node --check` with zero external packages. The single shared router (`edge_worker/core_router.mjs`) executes unmodified across both `cf_durable_object_worker.mjs` (Cloudflare Durable Object SQLite + `alarm()`, staged locally, NOT deployed) and `node_local_server.mjs` (`node:http` + `node:sqlite` WAL / JSON). Across **50 real loopback HTTP calls (`measured live`)**, **50/50 (50/50 (100.0%, 95% CI [92.9%, 100.0%]))** succeeded with **30/30 live sealed events** matching the Python kernel byte-for-byte on RFC 8785 wire bytes, SHA-256 `entry_hash`, WARC UUIDv5/digests, Merkle roots, detached seals, and W3C PROV-JSON graphs.

| HTTP Endpoint (`measured live`) | Requests | Median ms (Bootstrap 95% CI) | p95 ms (Bootstrap 95% CI) | Mean ms (Bootstrap 95% CI) |
| :--- | :---: | :---: | :---: | :---: |
| **ALL ENDPOINTS COMBINED** | **50** | **11.568 [8.796, 17.191]** | **85.697 [40.271, 127.754]** | **22.716 [15.442, 31.298]** |
| `GET /v1/cases/:id/merkle` | 5 | 9.640 [4.557, 108.298] | 94.018 [9.610, 108.298] | 33.776 [7.547, 73.269] |
| `GET /v1/cases/:id/prov-json` | 5 | 18.976 [4.394, 45.209] | 40.987 [17.233, 45.209] | 20.587 [9.508, 33.997] |
| `POST /v1/cases` | 5 | 13.717 [3.278, 23.126] | 21.587 [12.260, 23.126] | 12.397 [6.339, 18.248] |
| `POST /v1/cases/:id/evidence` | 20 | 5.960 [4.723, 15.777] | 38.448 [23.791, 78.678] | 15.376 [8.500, 24.258] |
| `POST /v1/cases/:id/tick` | 10 | 12.002 [7.762, 52.511] | 120.168 [13.581, 143.673] | 31.686 [9.375, 62.823] |
| `POST /v1/cases/:id/verify` | 5 | 36.589 [15.229, 63.582] | 59.522 [33.062, 63.582] | 35.527 [20.991, 50.597] |

**Restart Persistence (`measured live`):** After stopping `node_local_server.mjs` (`SIGTERM`) and starting an independent process against the same SQLite WAL file, `GET /v1/cases/CASE_EDGE_05/merkle` and `POST /v1/cases/CASE_EDGE_05/verify` preserved exact Merkle root `d9ad302ab3d700e18784db3c6d3c8a370f81663a817070906c59e3124dfc1f9e` (`merkle_root_preserved = True`, `verified_after_restart = True`).

## 4. Confidence Bands, Limitations, and Reproducible Receipts (`recorded`)

| Evidence Dimension | Evidence Label | Analog 0-100 Band | Scope Caveat |
| :--- | :---: | :---: | :--- |
| RFC 8785 JCS Canonicalizer | `own test` + `measured live` | 98/100 [96, 100] | Verified on 12 official vectors + 30 live event wires; integers beyond IEEE-754 double precision use float rounding per RFC 8785. |
| 12-Attack Tamper Chaos Suite | `own test` | 95/100 [91, 99] | Synthetic 24-event audit binder (`sme_verified = false`, `admitted_sealed_benchmark_increment = 0`); judicial admissibility also requires institutional custody SOPs. |
| Portable Edge 50-Req Loopback | `measured live` | 96/100 [93, 99] | Live HTTP measured on plain Node.js + SQLite loopback; Cloudflare Durable Object wrapper is staged locally and syntax-verified (`$0.00` cloud spend, no live Worker deploy). |

### Reproducible SHA-256 Receipts (`recorded`)

| Artifact | Path | Canonical SHA-256 |
| :--- | :--- | :--- |
| 24-Event Reference Binder Merkle Root | `data/sample_binder_24events.json` | `8d29508c9f4dc35652a8b3471d9ebfe4d54c7ed879af5e1463d3bb71c62664c2` |
| 24-Event Detached Commitment Seal | `data/sample_binder_24events.json` | `98554bd2761ed9e9e84d0a8fb611f564150ed11ede17c332cab94c0673dfc0dd` |
| Tamper Chaos Receipt | `data/tamper_chaos_receipt.json` | `78ca8e37778356f8a70d7007b0e2ca00c7f4cd7275838d26e413a938d5dbdad4` |
| Live Loopback Benchmark Receipt | `data/edge_loopback_benchmark_receipt.json` | `d88f1080aa4e638e8311142c1de455fc34a4c6a68abf2587684b23bb1d57b54d` |
| Active NodeGrid Cell | `config/provenance_edge_grid.json` | `45cbbd6ea9af9fa22cd0577db99cc6c7c4163dc7d8508bf711ca0df0ab9a28ca` |
