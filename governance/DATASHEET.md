# Datasheet for Datasets: PIU-Bench & OpenInvestigator Open-Science Release (v1.1)

**Format Standard:** Gebru et al. (2021), *Datasheets for Datasets* (Communications of the ACM, 64(12):86-92; arXiv:1803.09010).
**Release Date:** 2026-12-26 (Public GitHub Open-Science Release: `Amarel-Taylor-Scott/piu-bench-openinvestigator`).
**Provenance Firewall Status:** `sme_verified: false` | `admitted_sealed_benchmark_increment: 0` | `root_bulk_bytes_written: 0` | `local_ollama_calls: 0`.

---

## 1. Motivation

### 1.1 For what purpose was the dataset created?
This public open-science release packages the reproducible evaluation schemas, empirical cross-model and cross-harness receipts, protocol taxonomies, versioned prompt diffs, interactive zero-CDN studios, and verified public-archive pointers produced during the PIU-Bench ("Premature Investigative Under-Exploration"), OpenInvestigator, and Looped-Q-MoE x Engram x PACER research program (Volumes 16 through 36, December 2026). Standard LLM benchmarks measure static recall or single-turn code synthesis while missing critical investigative failures: accepting forged cover sheets, skipping follow-up verification questions, tipping off investigative targets prior to evidence preservation, overwhelming emotionally distressed witnesses with bureaucratic checklists, failing to separate adverse traps from matched lawful controls, and over-accusing on genuinely inconclusive files.

### 1.2 Who created the dataset and on behalf of which entity?
The repository was assembled by the PIU-Bench and OpenInvestigator Open-Science Research Engineering program under strict provenance isolation from sealed subject-matter-expert (SME) evaluation sets.

### 1.3 Who funded the creation of the dataset?
Offline verification, firewall scanning, LaTeX checking, interactive studio serving, and `pytest` execution incur **$0.00** USD cloud spend (`own test`). Live cloud inference receipts summarized in `benchmarks/unified_leaderboard_summary.jsonl` ran on Cloudflare Workers AI under explicit per-wave hard spend caps plus an ephemeral Google Colab NVIDIA A100-40GB session for `Qwen/Qwen4-35B-A3B-FP8` (`12.16` Colab CUs, `0` local Ollama calls, `measured live`).

---

## 2. Composition

### 2.1 What do the instances that comprise the dataset represent?
Every published artifact in this repository belongs to one of five strictly typed, firewall-verified public layers:
1. **Unified Model and Harness Leaderboard (`benchmarks/unified_leaderboard_summary.jsonl`):** **70** normalized evaluation rows spanning the 13-model live Suite A leaderboard (led by `#1 Qwen/Qwen4-35B-A3B-FP8` at `73.72 [70.09, 77.23]` on Colab A100 plus its `-40.08 pp` Guided H2 thinking-mode ablation and Suite B fact-reverification), the unconstrained late-2026 shootout (Vol 24), CLI agent arena (Vol 15), H5 iterative RAG lattice (Vol 13), token-ceiling sensitivity pairs (Vol 22), Looped-Q-MoE x Engram x PACER arms (Vol 27), 12-sector transfer (Vol 17), 4-arena fraud suite (Vol 28), 6,413-item question bank retrieval (Vol 30), prompt adjustment calibration (Vol 31), Hard-v2 headroom (Vol 32), 4-agent SUE/PEACE arena (Vol 34), and multimodal/haystack forensics (Vol 35).
2. **Unified Protocol and Schema Taxonomy (`benchmarks/protocol_taxonomy.jsonl`):** **63** public-safe structural schema descriptors covering the `H0` to `H7` + `OpenInvestigator` + `Looped-Q-MoE` ladder, 12 evaluation formats, 12 universal sectors, 4 multi-arena integrity schemas, 10 emotional pacing gates, 6 reverification protocols, 5 OpenInvestigator modular packages, and 4 sparse MoE expert pools.
3. **Versioned Prompt Adjustment Changelog (`benchmarks/prompt_adjustment_changelog.json`):** **12** deterministic `v1 -> v2` forensic prompt diffs (`ADJ-01` through `ADJ-12`) calibrated in Volume 31.
4. **Pointer-Only External Offload Manifest (`benchmarks/external_offload_manifest.json`):** Verified cryptographic SHA-256 pointers to **451,270** unique public-domain and CC-licensed court/hearing transcripts (**993,123,749** indexed words across **8** upstream public sources and **23** shards totaling **2.535 GiB** compressed, `recorded`) with **`root_bulk_bytes_written: 0`** in this repository.
5. **Public-Safe Papers & Zero-CDN Interactive Studios (`papers/`, `docs/studios/`):** **21** firewall-verified Formal Lean PDFs (Volumes 16 through 36), **15** scrubbed Markdown source monographs, and **11** zero-CDN standalone HTML studios served via GitHub Pages.

### 2.2 Explicit Firewall Between Sealed SME Benchmarks and Synthetic Research Derivatives
**CRITICAL PROVENANCE BOUNDARY:** This repository contains **zero** sealed SME benchmark files, **zero** private intake records, **zero** real/raw case exports (Volumes `01` through `10` and private intake clinic suites are strictly excluded), and **zero** unpublished fellowship/competition gold tasks. Every exported synthetic derivative row explicitly carries:
- `"sme_verified": false`
- `"admitted_sealed_benchmark_increment": 0`

No count, synthetic dossier, or variation in this repository increases the admitted task count of any sealed benchmark set.

### 2.3 Are there any errors, sources of noise, or redundancies?
- **Token-Ceiling and Thinking-Mode Confounds Quantified (Vols 22, 24, 25, 36):** Cramped `380-420` token caps induced `70.0%` truncation (`63/90`), collapsing `GLM-5.3` to `0.00` before recovery to `63.72` at `6,144` tokens. Similarly, enabling `Qwen 4` thinking mode under `3,072` tokens collapsed Guided `H2` by `-40.08 pp` (`90.62 -> 50.54`). Both cramped/thinking and direct/unconstrained arms are preserved explicitly so measurement ceilings are never confused with model cognition.
- **Small-n Live Sub-Splits:** Every proportion reports exact Wilson 95% confidence intervals and every continuous mean reports 5,000-resample percentile bootstrap 95% confidence intervals.
- **Deterministic Architecture Tests Separated From Live Inference:** Deterministic kernels (Vols 27, 29, 32 scorer calibration) are labeled `own test`, never conflated with `measured live` model runs.

### 2.4 Is the dataset self-contained, or does it link to external resources?
All benchmark JSON/JSONL summaries, governance documents, LaTeX preprint sources, Python verification primitives, 21 PDFs, and 11 interactive studios are **100% self-contained offline** with zero external CDNs. Bulk public-domain legal transcript archives (2.535 GiB compressed) are referenced strictly via upstream public repository identifiers and SHA-256 digests in `benchmarks/external_offload_manifest.json`.

---

## 3. Collection Process

### 3.1 How was the data associated with each instance acquired?
1. **Live Cloud Model & GPU Benchmarks (`measured live`):** Executed on 2026-12-26 against Cloudflare Workers AI (12 cloud models) and an ephemeral Google Colab NVIDIA A100-40GB vLLM instance (`Qwen/Qwen4-35B-A3B-FP8`, Apache-2.0 weights) with zero local Ollama calls.
2. **Deterministic Scoring, Firewall & Architecture Kernels (`own test`):** Pure-stdlib Python engines governed by declarative `NodeGrid` + `GridLedger` + `ParameterBounds` schemas (`config/release_manifest_grid.json`, `config/verification_gate_grid.json`), verified via `pytest` and AST conformance gates.
3. **Public-Domain & Open-License Discourse Archives (`recorded`):** Metadata and SHA-256 pointers harvested exclusively from public open-license legal archives (Old Bailey, ALEA KL3M PACER, Free Law Project, CourtListener, Pile-of-Law SCOTUS/OIG/NLRB, U.S. Congressional Hearings) plus live read-only public SEC EDGAR and Federal Register filings in Vol 36.

### 3.2 Ethical Review Processes
All synthetic benchmark cases use fictionalized, anonymized, or structural placeholder entities (`sme_verified: false`) with zero real private worker records. Outreach connector schemas enforce hard draft-only outbox isolation (`outbox_total_executions: 0`).

---

## 4. Preprocessing, Cleaning, and Anonymization

Every artifact published in this repository passed automated fail-closed scrubbing and scanning (`scripts/pre_publish_firewall.py` and `src/privacy_firewall.py`):
- **Zero raw PII hits** (emails, phone numbers, SSNs, tagged passport IDs) across all text files AND PyMuPDF-extracted text of all 21 PDFs.
- **Zero credential or token strings** and zero `.env` files.
- **Zero host-specific paths** scrubbed cleanly to relative repository paths or abstract `offload://` URIs.
- **Zero sealed benchmark leakage** (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`, zero Volumes 01..10 or private intake clinic rows).
- **Zero forbidden Unicode em/en dashes** and **zero external CDN links** across `docs/`.
- **100.0% SHA-256 checksum parity** across `SHA256SUMS.txt`.

---

## 5. Uses

### 5.1 Intended Uses
- Benchmarking frontier and open-weight LLMs on investigative rigor, contradiction detection, lawful-control specificity, fact reverification, emotional pacing, multimodal tamper detection, long-horizon retrieval, and inconclusive calibration.
- Evaluating investigative agent harnesses (`OpenInvestigator`, `H0..H7`, CLI agents) and sparse recurrent routing architectures (`Looped-Q-MoE x Engram x PACER`).
- Reproducing statistical confidence intervals, semantic scoring calibration, and conformance gates offline via `./REPRODUCE.sh`.

### 5.2 Prohibited Uses
- **No Sealed Benchmark Admissibility:** Synthetic derivatives MUST NOT be merged into sealed SME evaluation partitions or presented as SME-verified clinical/legal ground truth.
- **No Re-Identification or Automated Harassment:** Users MUST NOT attempt to re-identify anonymized subjects or repurpose investigative connectors for non-consensual scraping or unsolicited outreach.
- **No Autonomous Uncalibrated Adverse Action:** Passing the `70.0` usable threshold does not substitute for qualified human legal, clinical, or regulatory judgment.

---

## 6. Distribution

Distributed publicly on GitHub at `https://github.com/Amarel-Taylor-Scott/piu-bench-openinvestigator` with live zero-CDN interactive studios hosted on GitHub Pages at `https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/`. Code, verification scripts, and studios are licensed under **Apache-2.0**; synthetic schemas, documentation, and papers are licensed under **CC-BY-4.0**. See `governance/LICENSE_AND_PROVENANCE_POLICY.md`.

---

## 7. Maintenance

Maintained under append-only open-science versioning: historical receipts are preserved alongside new releases, every update regenerates `SHA256SUMS.txt`, and every commit must pass `./REPRODUCE.sh` with exit code `0` and `0` firewall violations. Errata and issues are tracked through the public GitHub repository issue tracker.
