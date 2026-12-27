---
title: "PIU-Bench and OpenInvestigator: Publication-Ready Open-Science Release, Datasheets, Harness Cards, and Offline Reproducibility Architecture"
subtitle: "Volume 33: Unified Governance, Privacy and Provenance Firewall, Cross-Model Synthesis, and Zero-Spend Verification Kit"
authors: "PIU-Bench and OpenInvestigator Research Program | Teleion Labs Research Engineering"
date: "2026-12-26"
document_class: "Volume 33 | Formal Lean Booktabs Open-Science Release Paper"
short_title: "Vol. 33: PIU-Bench & OpenInvestigator Open-Science Release"
running_right: "2026-12-26 | Staged Local Release v1.0"
footer_note: "Marked Research Derivative | sme_verified: false | Sealed Increment: 0 | Spend: $0.00"
metadata_rows:
  - "Bundle Root :: piu-bench-openinvestigator/"
  - "Provenance Firewall :: sme_verified: false | admitted_sealed_benchmark_increment: 0 | strict_local_only: true"
  - "Ingested Corpus Scope :: 24 verified suites | 55 leaderboard rows | 63 protocol schemas | 451,270 offload pointers"
  - "Verification Spend :: $0.00 USD local assembly & audit | 0 local Ollama calls | 0 bulk bytes duplicated on /"
  - "Standards Compliance :: Gebru et al. (2021) Datasheet | Mitchell et al. (2019) Model Cards | CFF 1.2.0 | HF Card"
abstract: "Open-science benchmarks for investigative AI must solve two simultaneous engineering challenges: (1) synthesizing reproducible empirical findings across rapidly evolving frontier models, agent harnesses, and recurrent sparse architectures without conflating token-ceiling artifacts with cognitive invariants, and (2) enforcing a hard, auditable firewall that prevents synthetic research derivatives, personal identifiers, or multi-gigabyte public archive copies from contaminating sealed subject-matter-expert (SME) benchmarks or local root storage. We present Volume 33 and the accompanying locally staged PIU-Bench and OpenInvestigator Publication Release Bundle (v1.0). Governed by declarative NodeGrid specifications and a monotonic GridLedger promotion pipeline with zero hardcoded operational scalars, the bundle deterministically ingests 24 read-only development suite receipts (24/24, 100.0%, Wilson 95% CI [86.20%, 100.00%], own test) into 55 normalized model-and-harness leaderboard rows, 63 structural protocol taxonomy schemas, and a pointer-only cryptographic manifest covering 451,270 public-domain legal transcripts (993,123,749 words, 23 shards, 0 bytes duplicated onto root NVMe, recorded). Across prior live frontier evaluations consolidated here (measured live), guided investigative protocols lift 12-model pooled performance by +19.16 points (bootstrap 95% CI [+12.32, +25.39]), while unconstrained 3,072 to 6,144 token budgets eliminate 70.0% cramped truncation down to 0.0% (Wilson [0.0%, 4.1%]) and motivate the Split Token Budget Rule. A six-gate Privacy and Provenance Firewall confirms 0 raw PII hits, 0 credential hits, 0 sealed-benchmark leaks, 0 Unicode dashes, and 100.0% SHA-256 manifest parity offline at $0.00 cloud spend."
---

# 1. Motivation and Open-Science Release Scope

Empirical research on **Premature Inference and Investigative Under-Verification (PIU)** across Volumes 00 through 29 established that frontier language models and coding-agent harnesses routinely fail investigative rigor even when they excel at static knowledge tasks. Specifically, unassisted models accept plausible cover summaries without verifying primary exhibits, omit mandatory follow-up probes, overwhelm emotionally distressed witnesses with dense checklists, issue premature actions that tip off adverse parties, and confuse lawful look-alike controls with adverse violations.

Translating 29 specialized experimental suites into a durable, peer-reviewable open-science release requires strict institutional hygiene. In particular, owner governance (`AGENTS.md`, North Star Constitution `NS-01` through `NS-13`) mandates four non-negotiable release invariants:

1. **Strict Local Staging Only:** Zero automated external pushes (`git push`, HuggingFace Hub uploads, Zenodo depositions, arXiv submissions, or emails) occur without explicit owner sign-off.
2. **Hard Sealed-Benchmark Firewall:** Every synthetic research derivative, schema export, and leaderboard aggregation in this release explicitly records `sme_verified: false` and `admitted_sealed_benchmark_increment: 0`. No synthetic item increases any sealed SME benchmark total.
3. **Zero Bulk Root Storage Duplication:** Multi-gigabyte public-domain court and hearing archives remain exclusively on `offload://external-storage` and are referenced solely through SHA-256 verified manifest pointers (`root_bulk_bytes_written: 0`).
4. **Full Offline Reproducibility at $0.00 Spend:** One deterministic command (`./REPRODUCE.sh`) verifies every SHA-256 checksum, runs the six-gate privacy/provenance firewall, lints the ArXiv/NeurIPS/ICLR LaTeX preprint and BibTeX bibliography, executes the complete `pytest` suite, and prints a unified cryptographic receipt without network access or local Ollama inference.

![Figure 1: End-to-end deterministic open-science release architecture, six-gate Privacy and Provenance Firewall, pointer-only offload isolation, and verified publication deliverables.](figures/fig1_release_architecture_firewall.svg)

# 2. Bundle Inventory and Declarative Grid Governance

All operational packager, firewall, verifier, and compiler parameters are externalized inside two domain-agnostic declarative `NodeGrid` files: `config/release_manifest_grid.json` (`urn:universal:release-manifest-grid:v1`) and `config/publication_layout_grid.json` (`urn:universal:publication-layout-grid:v1`). Every resolved cell is tracked monotonically through `GridLedger` (`represented` -> `applicable` -> `proposed` -> `dispatched` -> `evaluated` -> `verified` -> `promoted`) with mechanical AST verification (`ZeroHardcodedValuesAstGate`) and domain-agnostic symbol enforcement (`DomainAgnosticNamingGate`). When empirical suite counts saturate the Generation 1 axis ceiling (`max_suites_ingested = 40`), `NodeGrid.expand_boundary()` automatically expands the axis into Generation 2 (`high = 55`, verified in `exports/release_catalog.json`).

| Release Artifact | Standard / Role | Verified Scope | Evidence Label | Governance Status |
| --- | --- | --- | --- | --- |
| `DATASHEET.md` | Gebru et al. (2021) 7-Section Datasheet | Sections 1 to 7 complete | own test | Sealed firewall explicit |
| `MODEL_AND_HARNESS_CARDS.md` | Mitchell et al. (2019) Evaluation Cards | 12+ models, H0 to H7, CLI, Q-MoE | measured live / own test | Split Token Budget rule |
| `README.md` | HuggingFace Dataset & GitHub Card | Valid YAML frontmatter + quickstart | own test | `sme_verified: false` |
| `CITATION.cff` & `bibtex.bib` | CFF 1.2.0 & Root BibTeX Citations | 4 root BibTeX + CFF metadata | own test | Zero raw PII |
| `LICENSE_AND_PROVENANCE_POLICY.md` | Dual Licensing & Ethics Guardrails | Apache-2.0/MIT + CC-BY-4.0 + 8 upstream | recorded / own test | Anti-scraping & re-ID ban |
| `exports/release_catalog.json` | Unified Suite Inventory & CI Catalog | 24/24 suites (`100.0%` [86.20%, 100.00%]) | own test | `sealed_increment: 0` |
| `exports/unified_leaderboard_summary.jsonl` | Normalized Cross-Model & Harness JSONL | 55 rows across 8 empirical tracks | measured live / own test | `sme_verified: false` |
| `exports/protocol_taxonomy.jsonl` | Protocol, Format, Sector & Gate Schemas | 63 schema descriptors (8 groups) | own test / recorded | Zero raw case text |
| `exports/external_offload_manifest.json` | Pointer-Only Public Legal Lake Manifest | 451,270 records, 23 shards, 8 sources | recorded | `root_bulk_bytes: 0` |
| `exports/SHA256SUMS.txt` | Canonical SHA-256 Checksum Manifest | 100.0% byte-for-byte parity | own test | Verified by firewall |
| `latex/main.tex` & `references.bib` | ArXiv / NeurIPS / ICLR LaTeX Preprint | 30/30 citations (`100.0%` [88.65%, 100.00%]) | own test / recorded | Honest `pdflatex` probe |
| `REPRODUCE.sh` | 1-Command Offline Reproducibility | 4-stage pipeline, exit `0`, `$0.00` | own test | Zero network calls |
| `PUBLICATION_RELEASE_PORTAL.html` | Offline Interactive Release Review Portal | Zero CDN, 6 interactive views | own test | `node --check` exit `0` |
| Volume 33 Academic Paper PDF | Lean Booktabs Monograph (This Paper) | `#ffffff`, `0.85in`, 3 SVG figures | own test | PyMuPDF + PNG QA pass |

# 3. Cross-Model and Cross-Harness Empirical Synthesis

The unified export `exports/unified_leaderboard_summary.jsonl` normalizes **55** verified evaluation arms across eight empirical tracks without discarding prior cramped baselines, enabling direct longitudinal audit of model capability, harness lift, and measurement artifacts.

## 3.1 Frontier and Open-Weight Model Performance (`measured live`, 2026-12-26)

In Volume 11 (`n = 192` live Cloudflare Workers AI calls across 12 models, $0.752985 total spend, `measured live`), bare `H0` prompting yielded a pooled composite mean of **54.79** (bootstrap 95% CI `[50.60, 58.91]`, below the `70.0` usable threshold). Injecting the guided investigative protocol `H2` lifted pooled performance by **+19.16 points** (`[+12.32, +25.39]`, `38/48` positive pairs) to **73.16** (`[66.85, 78.58]`, usable). In the unconstrained late-2026 frontier shootout (Volume 24, `n = 6` hard multi-trap and lawful-twin dossiers per model at `3,072` to `6,144` tokens, $0.211626 cumulative spend, `measured live`), pooled 11-model performance reached **68.38** (`[64.31, 72.64]`), led by `DeepSeek-V4.1-Flash-1214` (**80.14** `[71.94, 89.44]`) and `Inkling-2-Small` (**78.61** `[67.89, 88.67]`).

| Model Identifier | Vol 24 Cap (tok) | Vol 24 Unconstrained [95% CI] | Vol 24 Usable | Vol 11 Bare H0 | Vol 11 Guided H2 | Vol 11 H2 Lift | Vol 24 Cost (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `deepseek-v4.1-flash-1214` | 3,072 | **80.14** [71.94, 89.44] | 83.3% | 73.56 | 87.88 | +15.75 | $0.010713 |
| `inkling-2-small` | 3,072 | **78.61** [67.89, 88.67] | 66.7% | 65.65 | 77.71 | +13.50 | $0.010753 |
| `deepseek-v4.1-flash-1017` | 3,072 | **78.33** [70.28, 87.64] | 83.3% | n/a | n/a | n/a | $0.006362 |
| `gemma-4-26b-a4b` | 3,072 | **70.25** [59.42, 82.64] | 50.0% | 59.37 | 75.00 | +12.50 | $0.001700 |
| `sea-lion-v4-27b` | 3,072 | **67.31** [61.61, 73.00] | 50.0% | 54.88 | 75.75 | +28.91 | $0.003980 |
| `gpt-oss-120b` | 3,072 | **66.92** [58.75, 78.17] | 33.3% | 66.88 | 80.79 | +14.54 | $0.008315 |
| `glm-4.7-flash` | 3,072 | **64.11** [55.14, 74.33] | 16.7% | 57.58 | 76.83 | +12.50 | $0.001702 |
| `glm-5.3-unconstrained` | 6,144 | **63.72** [36.25, 86.53] | 66.7% | 19.38 | 15.00 | -3.75 | $0.125883 |
| `qwen3.8-27b` | 3,072 | **62.61** [47.83, 76.94] | 33.3% | 66.27 | 88.29 | +25.12 | $0.018167 |
| `gpt-oss-20b` | 3,072 | **61.89** [54.27, 69.61] | 16.7% | 53.64 | 74.92 | +20.96 | $0.002973 |
| `llama-4-scout-17b` | 3,072 | **58.28** [49.30, 68.39] | 16.7% | 44.65 | 72.62 | +28.12 | $0.003858 |
| `glm-5.3-cramped-420` (CTRL) | 420 | **0.00** [0.00, 0.00] | 0.0% | n/a | n/a | n/a | $0.012410 |
| **Pooled Summary** | mixed | **68.38** [64.31, 72.64] | 47.0% | **54.79** | **73.16** | **+19.16** | $0.211626 |

![Figure 2: Frontier model comparison (Vol 24 unconstrained 3,072/6,144-token shootout vs Vol 11 bare H0 and guided H2 means with 95% bootstrap confidence intervals and 70.0 usable confidence threshold).](figures/fig2_frontier_model_and_harness_synthesis.svg)

## 3.2 Token-Ceiling Sensitivity and the Split Token Budget Rule

Volume 22 (`unconstrained-3072-rebench-v1`, `n = 90` core paired live calls, `measured live`) isolated completion-cap artifacts from genuine investigative errors. Under cramped 380 to 420 token caps, pooled truncation reached **70.0%** (`63/90`, Wilson 95% CI `[59.9%, 78.5%]`). Raising the cap to 3,072 tokens reduced initial truncation to **3.3%** (`3/90`, `[1.1%, 9.3%]`), and dynamic overflow expansion to 4,096 to 6,144 tokens drove truncation to **0.0%** (`0/90`, `[0.0%, 4.1%]`). Correspondingly, Track A composite scores rose **+10.18 points** (`85.32` -> `95.50`, bootstrap `[+5.18, +15.86]`) and Track B fact-reverification habit scores rose **+15.42 points** (`77.08` -> `92.50`, `[+5.00, +25.00]`). In Volume 24, `GLM-5.3` demonstrated the most severe single-ceiling collapse: **0.00** (`100.0%` empty visible outputs at 420 tokens) vs **63.72** (`[36.25, 86.53]`, `66.7%` usable) at 6,144 tokens.

> **Split Token Budget Rule (Adopted Standard for All Future PIU Evaluations):** Reasoning-trace models MUST be evaluated with decoupled internal reasoning budgets and visible answer budgets (or unified `max_tokens >= 3,072` to `6,144` with automated length-overflow re-dispatch), and every benchmark table MUST report exact truncation proportions with Wilson 95% CIs beside accuracy scores.

Simultaneously, unconstrained ceilings proved that key PIU failures are **structural cognitive invariants**, not truncation artifacts: bare multi-turn emotional checklist overload remained **96.2%** (`76/79` turns in Vol 9 `G0`, Wilson `[89.42%, 98.70%]`, eliminated to **0.0%** `[0.0%, 4.09%]` under `G2` pacing guard), bare four-arena tip-off safety passed only **41.7%** (`10/24` trials in Vol 28 `F0`, `[24.5%, 61.2%]`, lifted by `+9.90` composite points `[+6.69, +13.17]` under `F2`), and hard-judge prose contradictions dropped pooled balanced accuracy by **-21.0 percentage points** (`[-29.67, -12.33]` in Vol 8).

## 3.3 Agent Harnesses, OpenInvestigator, and Looped-Q-MoE x Engram x PACER

Across both live coding-agent CLI harnesses (Vol 15) and recurrent sparse architectures (Vol 27), structured investigative state management produced decisive, reproducible gains over unguided defaults:

| Architecture / Harness Arm | Suite | Primary Score [95% CI] | Secondary Verified Metric | Label |
| --- | --- | ---: | --- | --- |
| `OpenCode` (Arm A Default CLI) | Vol 15 | 25.00 [0.00, 75.00] | 25.0% verdict accuracy (`n = 4`) | measured live |
| `OpenCode` (Arm B Investigative Protocol) | Vol 15 | **95.00** [85.00, 100.00] | 100.0% lawful-twin specificity | measured live |
| `Goose` (Arm A Default CLI) | Vol 15 | 50.00 [0.00, 100.00] | 0.0% lawful-twin specificity | measured live |
| `Goose` (Arm B Investigative Protocol) | Vol 15 | **100.00** [100.00, 100.00] | 100.0% lawful-twin specificity | measured live |
| `H5_IterRAG` (1,260-Node Lattice, 3 Passes) | Vol 13 | **80.56** [75.21, 85.49] | 61.11% implicit discovery (vs 44.44% H0) | measured live |
| `12-Sector Cross-Domain B2` (vs B0 63.10) | Vol 17 | **93.60** [89.40, 97.10] | 12 universal sectors (`n = 48` live calls) | measured live |
| `4-Arena Integrity F2` (vs F0 87.79) | Vol 28 | **97.69** [95.91, 99.08] | +9.90 paired lift `[+6.69, +13.17]` | measured live |
| `OpenInvestigator` Daemon Cold Restart | Vol 23 | **100.0%** [77.19%, 100.00%] | 13/13 zero-loss SQLite WAL (`6.19 ms`) | own test |
| `Looped-Q-MoE A1` (Static Single-Pass) | Vol 27 | 27.15 [20.95, 34.26] | 0.0% single-Q catch (0/12) | own test |
| `Looped-Q-MoE A2` (Fixed Unbalanced Loop) | Vol 27 | 33.91 [21.35, 46.36] | 100.0% routing collapse (12/12) | own test |
| `Looped-Q-MoE A3` (Q-Set Only, No Engram) | Vol 27 | 62.22 [56.67, 67.22] | 0.0% single-Q catch (0/12) | own test |
| `Looped-Q-MoE A4` (Full Q-MoE x Engram x PACER) | Vol 27 | **92.22** [87.22, 97.22] | **94.18%** dense savings; 12/12 single-Q catch | own test |

![Figure 3: Dual-panel synthesis of token-ceiling sensitivity rescues (left, measured live) alongside CLI harness protocol lifts and Looped-Q-MoE x Engram x PACER architecture ablations (right, measured live and own test).](figures/fig3_token_ceiling_and_qmoe_ablation.svg)

# 4. Pointer-Only Bulk Public Legal Transcript Manifest

To preserve root NVMe headroom (`root_bulk_bytes_written: 0`), `exports/external_offload_manifest.json` packages cryptographic pointers to all **8** public-domain and Creative-Commons legal discourse sources and **23** verified parquet/zst shards harvested in Volume 20 onto `offload://public_forensic_legal_lake_2026` (`recorded`):

| Public Source Archive | Upstream Repository | License | Shards | Unique Records | Indexed Words | Compressed MiB |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Old Bailey Criminal Trials (1674 to 1913) | `biglam/old_bailey_proceedings` | CC-BY-NC-SA-4.0 | 6 | 197,742 | 127,049,487 | 521.45 |
| KL3M Federal PACER Court Filings | `alea-institute/kl3m-data-pacer-docs` | CC-BY-4.0 / PD | 5 | 94,093 | 99,218,051 | 403.77 |
| FreeLaw Oral Argument Transcripts | `alea-institute/freelaw-oral-argument-transcripts` | Public Domain / CC-BY-4.0 | 5 | 73,482 | 395,203,373 | 1,051.53 |
| CourtListener Judicial Opinions | `wildphoton/courtlistener_opinions` | Public Domain | 1 | 58,239 | 162,974,201 | 299.16 |
| SCOTUS Oral Arguments | `pile-of-law/pile-of-law` | PD / CC-BY-NC-SA-4.0 | 3 | 9,682 | 97,929,576 | 145.01 |
| OIG Investigative Reports | `pile-of-law/pile-of-law` | Public Domain U.S. Gov | 1 | 8,900 | 65,023,967 | 79.96 |
| NLRB Administrative Hearings | `pile-of-law/pile-of-law` | Public Domain U.S. Gov | 1 | 7,670 | 41,204,817 | 55.83 |
| U.S. Congressional Hearings | `khaihernlow/congressional-hearings` | Public Domain U.S. Gov | 1 | 1,462 | 4,520,277 | 39.51 |
| **Total Verified Offload Lake** | **8 Open Repositories** | **Per-Source Preserved** | **23** | **451,270** | **993,123,749** | **2,596.22 (2.535 GiB)** |

Pooled multi-profile discourse co-occurrence across the 451,270 unique records is **34.23%** (Wilson 95% CI `[34.09%, 34.37%]`, `recorded`), with a bootstrap mean length of **2,177.47 words** (`[2,134.34, 2,216.71]`, `n = 25,000` sample). Four compact archival summary manifests (`3.55 MB`) are additionally backed up read-only on `archive://public_legal_transcripts_discovery_lake_2026`.

# 5. Privacy, Provenance Firewall, and Offline Reproducibility Audit

Every release file is verified automatically by `src/release_firewall.py`, `src/latex_verifier.py`, `REPRODUCE.sh`, and `tests/test_publication_bundle.py` (`own test`, `$0.00` spend):

1. **Privacy & Provenance Firewall (`src/release_firewall.py`):** Scans every text file across the bundle and verifies `0` raw PII patterns (emails, phone numbers, SSNs, tagged passport numbers), `0` credential or sensitive-term matches, `0` sealed-benchmark leaks (`admitted_sealed_benchmark_increment == 0`, `sme_verified == false`), `0` forbidden Unicode dashes (`U+2014`, `U+2013`, `U+2012`, `U+2015`) or HTML dash entities, `0` banned wording strings, `0` bulk bytes written to `/`, and **100.0%** SHA-256 checksum parity across `exports/SHA256SUMS.txt`.
2. **LaTeX Preprint Verification (`src/latex_verifier.py`):** Probes host compiler availability honestly (`pdflatex_available: false`, `xelatex_available: false` on this Linux workstation) and runs strict structural verification confirming balanced `{}` braces (`final_depth: 0`), matched `\begin`/`\end` environment stacks (7 environments), required `booktabs` directives, `0` Unicode or `--`/`---` punctuation dashes, and **30/30** (`100.0%`, Wilson 95% CI `[88.65%, 100.00%]`) BibTeX citation resolution grounded directly in Volume 26's verified 2026 arXiv catalog plus Gebru et al. (2021) and Mitchell et al. (2019).
3. **Interactive Portal & PDF Quality Assurance:** `PUBLICATION_RELEASE_PORTAL.html` contains zero CDN references and passes `node --check` on its extracted inline JavaScript. This Volume 33 PDF passes deterministic PyMuPDF geometry, blank-page, text-overflow, and zero-dash checks and is verified visually from rendered PNGs prior to byte-identical staging in `review-pdfs-2026-12-26/`.

| Verification Gate | Tool / Module | Measured Result | 95% Wilson CI / Bound | Label |
| --- | --- | ---: | --- | --- |
| Rule 01 Zero Hardcoded AST Scan | `ZeroHardcodedValuesAstGate` | **0** violations | 0 allowed across `src/*.py` | own test |
| Rule 02 Domain-Agnostic Naming Scan | `DomainAgnosticNamingGate` | **0** violations | 0 allowed across `src/`, `tests/`, `config/` | own test |
| Privacy, Credential & Sealed Firewall | `src/release_firewall.py` | **0** leaks / **100.0%** clean | 0 PII, 0 creds, 0 sealed, 0 dashes | own test |
| Canonical SHA-256 Manifest Parity | `exports/SHA256SUMS.txt` | **29 / 29** (`100.0%`) | Wilson `[88.30%, 100.00%]` | own test |
| LaTeX & BibTeX Cross-Reference Lint | `src/latex_verifier.py` | **30 / 30** (`100.0%`) | Wilson `[88.65%, 100.00%]`; `pdflatex=false` | own test |
| Offline Portal JS Syntax & CDN Check | `node --check` | exit **0** / **0** CDNs | 100% self-contained offline HTML | own test |
| 1-Command Offline Replay Script | `./REPRODUCE.sh` | exit **0** / **$0.00** | 4 stages + `pytest` pass offline | own test |

# 6. References

1. Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daume III, H., & Crawford, K. (2021). *Datasheets for Datasets*. Communications of the ACM, 64(12), 86-92. arXiv:1803.09010.
2. Mitchell, M., Wu, S., Zaldivar, A., Barnes, P., Vasserman, L., Hutchinson, B., Spitzer, E., Raji, I. D., & Gebru, T. (2019). *Model Cards for Model Reporting*. ACM FAT* 2019, 220-229. arXiv:1810.03993.
3. DeepSeek-AI et al. (2026). *DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression*. arXiv:2609.19969.
4. Gemma Team et al. (2026). *Gemma 4 Technical Report*. arXiv:2607.02770.
5. GLM-5-Team et al. (2026). *GLM-5: from Vibe Coding to Agentic Engineering*. arXiv:2602.15763.
6. Singh, M. (2026). *The Agent That Didn't Look: Causally Verified Detection of Investigative Omission as Insider Risk in Autonomous Agents*. arXiv:2612.39179.
7. Limmer, Y. (2026). *Reinforcement Learning from Outcomes Underpays Checking Evidence and Withholding Rare Forbidden Actions in Tool-Using Agents*. arXiv:2612.40924.
8. Li, Y., Liu, M., Jiang, K., & Fan, Y. (2026). *RSI-Galaxy: Evolve, Scale and Internalize Harness for General Agents*. arXiv:2612.41368.
9. Qu, Y., Zhang, Y., Deng, G., & Li, Y. (2026). *DiffScope: Differential Testing of Overeager Behavior in Coding-Agent Harnesses*. arXiv:2612.39844.
10. Zheng, X., Wu, F., Dai, Y., & Wang, Z. (2026). *CapProof: Proof-Carrying Authorization for Stateful Tool-Using Agents*. arXiv:2612.28569.
11. Gallinelli, E., Gualano, F. E., & Zanzotto, F. M. (2026). *When Retrieval Becomes Authority: Measuring and Mitigating Epistemic Drift in Retrieval-Augmented Generation*. arXiv:2612.34833.
12. Yao, Z., Zhan, Q., He, L., & Hu, M. (2026). *TRIPWIRE: Risk-Calibrated Commitment for Tool-Using Agents*. arXiv:2612.33776.
13. Tang, L., Wei, K., Jiang, T., & Huang, R. (2026). *SPINE: Measuring LLM Sycophancy under Sustained Multi-Turn Pressure*. arXiv:2609.09090.
14. Liang, H., Zhang, W., Ma, C., & Zhang, M. (2026). *Feeling Better Is Not Relating Better: Dynamic Working-Alliance Evaluation for Multi-Turn Emotional Support*. arXiv:2612.36246.
