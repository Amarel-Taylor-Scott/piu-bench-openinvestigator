# PIU-Bench & OpenInvestigator

**Measuring and Solving Premature Investigative Under-Exploration (PIU) Across Frontier LLMs, Agent Harnesses, Recurrent Sparse Memory, and Multimodal Forensics**

[![GitHub Pages Studios](https://img.shields.io/badge/Interactive_Studios-GitHub_Pages_(Zero--CDN)-1e3a5f?style=flat-square)](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/)
[![License: Apache-2.0 / CC-BY-4.0](https://img.shields.io/badge/License-Apache--2.0_%2F_CC--BY--4.0-1e3a5f?style=flat-square)](LICENSE)
[![Provenance: Synthetic Derivative](https://img.shields.io/badge/SME_Verified-false_(Sealed_Increment_0)-475569?style=flat-square)](governance/LICENSE_AND_PROVENANCE_POLICY.md)
[![Reproducibility: Offline SHA-256](https://img.shields.io/badge/Reproduce-./REPRODUCE.sh_(%240.00)-1e3a5f?style=flat-square)](REPRODUCE.sh)

> **Mandatory Provenance & Evaluation Boundary:** Every benchmark derivative, schema, leaderboard aggregation, studio dataset, and paper in this public repository is a **marked synthetic research derivative** (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`) kept strictly separate from sealed subject-matter-expert (SME) evaluation sets. Zero private case files, zero raw personal data, and zero local Ollama inferences (`local_ollama_calls: 0`) are included. Every quantitative number carries an explicit provenance label (`measured live`, `recorded`, `own test`, or `modeled`) with exact Wilson 95% confidence intervals on proportions and 5,000-resample seeded bootstrap 95% confidence intervals on means.

---

## Live Interactive Research Portal & Zero-CDN Studios (GitHub Pages)

Browse the full interactive benchmark portal and **12 standalone, zero-CDN HTML studios** live on GitHub Pages:

**Portal:** [https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/)

| Studio | Live Link (GitHub Pages) | Volume | Capabilities |
| :--- | :--- | :---: | :--- |
| **3D WebGL2 / Three.js Epistemic Graph** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/threejs-epistemic-graph.html) | Vol 29 | Interactive 3D investigative belief-revision graph (`EG-01..03`), 3-gen evolution (`53.27 -> 94.47`) |
| **Unified 6,413-Item Question Bank Explorer** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/question-bank-6413.html) | Vol 30 | Filterable gold-vs-defective forensic questions across 12 phases, 16 domains, 10 emotional gates |
| **120 Situations & 120 Prompt Architectures** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/situation-prompt-factory.html) | Vol 31 | Side-by-side `v1 -> v2` prompt diffs (`ADJ-01..12`), adverse vs lawful twin explorer |
| **Verification & Semantic Scorer Dashboard** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/verification-dashboard.html) | Vol 32 | Context-aware semantic scorer (`F1 38.1% -> 100.0%`), Hard-v2 headroom, cross-suite audit |
| **Open-Science Publication Release Portal** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/publication-portal.html) | Vol 33 | Interactive leaderboard, taxonomy browser, offload manifest, firewall receipt viewer |
| **Adversarial 4-Agent SUE/PEACE Arena** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/adversarial-sue-arena.html) | Vol 34 | Live 4-agent turn-by-turn cross-examination transcripts, 1,080-tactic forensic bank |
| **Multimodal Forensics & 64K Haystack** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/multimodal-haystack.html) | Vol 35 | Binary PDF/Excel/image/prosody probes, `33K-68.9K` depth curves, inconclusive calibration |
| **Public Company, Civic & Fraud Studio** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/public-company-civic-fraud.html) | Vol 28 | 4-arena SEC/municipal/TBML/fraud dossiers, `F0 -> F2` safety & non-tip-off comparisons |
| **Looped-Q-MoE x Engram x PACER Studio** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/looped-qmoe-pacer.html) | Vol 27 | Loop-by-loop sparse expert routing across 1,294 experts, BlockAttnRes, PACER halting |
| **OpenInvestigator MCP Cockpit Preview** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/openinvestigator-cockpit.html) | Vol 16 | 10-tool MCP forensic harness cockpit, 1,282-node checklist lattice, safe outbox gate |
| **Double-Blind Human SME Workbook** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/blind-sme-workbook.html) | Vol 36 | Offline zero-leakage 24-packet double-blind grading workbook on synthetic Vol 24/28 cases |
| **Weight-Trained vs Base LoRA+DPO Studio** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/trained-vs-base-weights.html) | Vol 37 | Real Colab L4 SFT+DPO weight training (`70.13 -> 84.13`, `+14.00`, `p=0.0002`, 24-case side-by-side diffs) |

---

## Abstract

Frontier language models and coding-agent harnesses increasingly saturate static knowledge benchmarks yet fail systematically on **Premature Investigative Under-Exploration (PIU)**, also termed the **Bad Investigator Problem**: accepting plausible cover summaries without verifying primary exhibits, skipping decisive follow-up questions, tipping off investigative targets prior to evidence preservation, overwhelming emotionally distressed witnesses with bureaucratic walls of text, failing to discriminate adverse traps from lawful look-alike controls, and misclassifying genuinely inconclusive files as guilty.

This open-science release unifies **PIU-Bench** (deterministic evaluation suites, context-aware semantic scoring, adversarial multi-agent arenas, multimodal forensics, and public-domain legal transcript benchmarks), **OpenInvestigator** (an MCP-backed forensic agent harness with durable SQLite WAL state, 10 emotional pacing gates, preclusion logic, and draft-only outreach isolation), and **Looped-Q-MoE x Engram x PACER** (a 1,294-expert recurrent sparse routing architecture with O(1) conditional single-question Engram memory and adaptive PACER halting). All operational thresholds, statistical evaluators, and firewall gates are governed by externalized declarative **Configuration Settings Grids** (`NodeGrid` + `GridLedger` + `ParameterBounds`) with mechanical AST zero-magic-literal and domain-agnostic naming conformance gates.

---

## Headline 13-Model Live Leaderboard (`measured live`, 2026-12-26)

Evaluated across the standardized 16-slot Suite A battery (`8` Bare `H0` dossiers including `3` matched lawful twins and code-switched Taglish `SME-FB-002`, `4` Guided `H2` dossiers measuring paired `H2 - H0` protocol lift, and `4` Turn-1 emotional-gate stress cases) using an identical deterministic zero-LLM-judge scorer (`Overall = 0.45 * H0 + 0.25 * H2 + 0.30 * Suite2_EI`, analog usable threshold `>= 70.0`). Confidence intervals use exact Wilson 95% intervals for proportions and 5,000-resample seeded percentile bootstrap 95% intervals for continuous means.

| Rank | Model | Overall [95% Bootstrap CI] | Band | Bare H0 | Guided H2 | Paired H2-H0 Lift | Lawful Spec. | Mean 13x13 H2H Win | Execution Track |
| :---: | :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **#1** | **Qwen/Qwen4-35B-A3B-FP8 (Direct Parity)** | **73.72 [70.09, 77.23]** | **usable** | **76.04** | **90.62** | **+9.79** | **100.0%** | **80.2%** | Colab A100-40GB (`vLLM`, `3,072` tok, `effort=off`, `12.16` CUs) |
| **#2** | **DeepSeek V4.1 Flash** (`1214`) | **71.92 [67.74, 75.80]** | **usable** | 73.56 | 87.88 | +15.75 | 93.3% | 78.1% | Cloudflare Workers AI (`measured live`) |
| #3 | GPT-OSS 120B | 67.65 [61.72, 73.18] | borderline | 66.88 | 80.79 | +14.54 | 100.0% | 67.2% | Cloudflare Workers AI (`measured live`) |
| #4 | Qwen 3.8 27B | 67.45 [63.68, 71.20] | borderline | 66.27 | 88.29 | +25.12 | 93.3% | 63.3% | Cloudflare Workers AI (`measured live`) |
| #5 | Inkling 2 Small | 65.46 [58.92, 71.14] | borderline | 65.65 | 77.71 | +13.50 | 93.3% | 58.1% | Cloudflare Workers AI (`100.00/100` unconstrained H4 & I2) |
| #6 | Gemma 4 26B-A4B | 61.85 [57.71, 66.61] | borderline | 59.37 | 75.00 | +12.50 | 83.3% | 47.7% | Cloudflare Workers AI (`measured live`) |
| #7 | GLM 4.7 Flash | 60.67 [55.85, 65.27] | borderline | 57.58 | 76.83 | +12.50 | 90.0% | 41.1% | Cloudflare Workers AI (`measured live`) |
| #8 | GPT-OSS 20B | 59.96 [54.83, 65.28] | borderline | 53.64 | 74.92 | +20.96 | 66.7% | 45.3% | Cloudflare Workers AI (`measured live`) |
| #9 | SEA-LION v4 27B | 59.65 [55.11, 64.54] | borderline | 54.88 | 75.75 | +28.91 | 73.3% | 43.2% | Cloudflare Workers AI (`measured live`) |
| #10 | Mistral Small 3.1 24B | 57.95 [52.37, 63.59] | borderline | 46.75 | 78.25 | +35.16 | 73.3% | 44.0% | Cloudflare Workers AI (`measured live`) |
| #11 | Llama 3.3 70B FP8 | 55.83 [51.62, 60.39] | borderline | 48.92 | 74.92 | +26.62 | 63.3% | 32.3% | Cloudflare Workers AI (`measured live`) |
| #12 | Llama 4 Scout 17B-16E | 54.27 [50.18, 57.90] | borderline | 44.65 | 72.62 | +28.12 | 30.0% | 27.6% | Cloudflare Workers AI (`measured live`) |
| #13 | GLM 5.3 (Cramped Ceiling Control) | 28.85 [17.31, 41.98] | weak | 19.38 | 15.00 | -3.75 | 50.0% | 21.9% | Recovers to `63.72 [36.25, 86.53]` at `6,144` tok (Vol 24) |

### Critical Deployment Discovery: The Qwen 4 & Inkling 2 Thinking-Mode Token-Budget Trap

Leaving chain-of-thought thinking active inside a shared `<= 3,072`-token completion ceiling creates a severe deployment failure mode documented across Volumes 22, 24, 25, and 36 (`measured live`):
- **Qwen 4 35B-A3B (`Vol 25`):** Switching from direct parity (`reasoning_effort = off`, `73.72`, `#1/13`) to thinking mode (`reasoning_effort = low`) under the exact same `3,072`-token cap crashes overall score by **`-13.48 pp`** to **`60.24 [54.62, 66.30]`** and crashes **Guided `H2` by `-40.08 pp` (`90.62 -> 50.54`)** because thinking traces consume `5,378` to `11,290` characters before reaching checklist Steps 2 to 5.
- **Inkling 2 Small (`Vol 22` & `Vol 36`):** Scores **`100.00 / 100`** on unconstrained stateful `H4` and `I2` tracks (Vol 22) and `#2` (`78.61`) in the unconstrained Vol 24 shootout, yet ignores `quiet=True` on Cloudflare under certain prompt skins (Vol 36 Skins C and D), exhausting `2,560` tokens inside hidden reasoning and emitting `0` visible output tokens.
- **Mandatory Mitigation (Split Token Budget Rule):** Always separate internal deliberation budgets (`reasoning_token_budget`) from visible structured output budgets (`visible_answer_budget`), disable thinking (`reasoning_effort = off`) under `<= 3,072`-token structured checklists, or provision `>= 6,144` tokens with automatic length-truncation expansion.

---

## Headline Cross-Volume Empirical Discovery Matrix (Volumes 16 through 37)

| Volume | Research Pillar | Key Quantitative Finding (95% CI) | Label | Artifacts |
| :---: | :--- | :--- | :--- | :--- |
| **Vol 16** | OpenInvestigator MCP Harness | 10 MCP forensic tools, 1,282 indexed lattice nodes, 5 modular packages, draft-only safety | `own test` | [PDF](papers/pdf/16_OpenInvestigator_OpenCode_Fork_RAG_Graph_And_PIU_Solution_Blueprint.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/openinvestigator-cockpit.html) |
| **Vol 17** | 12-Industry Universal Transfer | Single domain-agnostic protocol `B2` lifts 12 regulated industries from **`45.8% -> 95.8%`** usable (`+50.0 pp`, composite `63.1 -> 95.9`, **`24/24`** pairs improved) | `measured live` | [PDF](papers/pdf/17_Universal_12_Industry_Bad_Investigator_Taxonomy_And_Live_Transfer_Benchmark.pdf) / [MD](papers/markdown/17_universal_12_industry_transfer.md) |
| **Vol 18 & 20** | Public-Domain Legal Transcripts & Lake | **`109.5x`** human vs bare LLM follow-up persistence (`60.19%` continuation vs `0.02` bare); pointer-only manifest to **`451,270`** records / **`993,123,749`** words (`8` sources, `23` shards, `0 B` bulk copied) | `measured live` / `recorded` | [Vol 18 PDF](papers/pdf/18_Public_Domain_Grand_Jury_Police_Interview_And_Interrogatory_Corpus_Report.pdf) / [Vol 20 PDF](papers/pdf/20_Bulk_250K_Public_Legal_Transcript_Criminal_Civil_Discovery_And_Interrogatory_Data_Lake_Report.pdf) / [Manifest](benchmarks/external_offload_manifest.json) |
| **Vol 22** | Unconstrained `3,072`-Token Re-Benchmark | Truncation drops **`70.0% -> 0.0%`** (`63/90 -> 0/90`); real SQLite **`H4` (`98.27`) > `H2` (`93.78`) > `H0` (`94.44`)** while using **`28%` fewer tokens**; `gpt-oss-120b` rebounds `+57.38` | `measured live` | [PDF](papers/pdf/22_Unconstrained_3072_Token_Live_ReBenchmark_And_Ceiling_Sensitivity_Paper.pdf) / [MD](papers/markdown/22_unconstrained_3072_rebench.md) |
| **Vol 25** | Qwen 4 35B-A3B Colab A100 Benchmark | Claims **`#1 / 13`** at **`73.72 [70.09, 77.23]`** (Direct Parity; `H0 76.04`, `H2 90.62`, `100%` lawful spec., `80.2%` H2H); exposes `-40.08 pp` H2 thinking-mode token trap | `measured live` | [PDF](papers/pdf/25_Qwen4_35B_A3B_Live_Colab_GPU_Unconstrained_Benchmark_Paper.pdf) / [MD](papers/markdown/25_qwen4_colab_benchmark.md) |
| **Vol 27** | Looped-Q-MoE x Engram x PACER | **`1,294`** sparse experts (`34` routed + `1,260` O(1) Engram slots); **`A4 92.22 [87.22, 97.22]`** vs `A1 27.15`, **`94.18%`** active-expert compute savings vs dense | `own test` | [PDF](papers/pdf/27_Looped_Recursively_Adaptive_Question_Expert_MoE_Engram_PACER_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/looped-qmoe-pacer.html) |
| **Vol 28** | Public Companies, Civic Boards, TBML & Fraud | `48/48` live calls across 4 arenas: **`F0 87.79 -> F2 97.69`** (`+9.90 [6.69, 13.17]`); Non-Tip-Off Safety rises **`41.7% -> 91.7%`** | `measured live` | [PDF](papers/pdf/28_Public_Company_Municipal_Board_Cross_Border_And_Illicit_Fraud_Investigations_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/public-company-civic-fraud.html) |
| **Vol 29** | 3-Generation `Three.js`/WebGL2 Visual Evolution | SQLite taste ledger + MAP-Elites + 10D visual critic lifts 3D cockpit **`53.27 -> 81.06 -> 94.47`** (`+41.20`, **`10/10`** invariants passed) | `own test` | [PDF](papers/pdf/29_Persistent_Visual_Design_Evolution_And_ThreeJS_3D_Epistemic_Graph_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/threejs-epistemic-graph.html) |
| **Vol 30** | Unified `6,413`-Item Question Bank | Top-K retrieval lifts forensic composite **`Q0 88.57 -> Q2 98.81`** (`+10.24`); gold-vs-defective selection `100.0%` vs causal defect taxonomy diagnosis **`81.1%`** | `measured live` | [PDF](papers/pdf/30_Unified_5000_Investigative_Question_Bank_Calibration_And_Live_Retrieval_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/question-bank-6413.html) |
| **Vol 31** | `120` Situations + `120` Modular Prompts | 12 versioned diffs (`ADJ-01..12`) lift **`P1 83.77 -> P2 91.55`** (`+7.78`), adverse lift **`+14.42`**, witness `<= 65w` compliance **`0.0% -> 100.0%`** (`0/9 -> 9/9`) | `measured live` | [PDF](papers/pdf/31_Expanded_120_Situations_120_Prompt_Architectures_And_Prompt_Adjustment_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/situation-prompt-factory.html) |
| **Vol 32** | Context-Aware Semantic Scorer & Hard-v2 | Semantic directional/clause scorer lifts gold calibration **`F1 38.1% -> 100.0%`**, **`FPR 70.0% -> 0.0%`**; Hard-v2 restores headroom (**Bare `81.32` -> Protocol `92.03`**) | `own test` / `measured live` | [PDF](papers/pdf/32_Cross_Suite_Verification_Scorer_Calibration_And_Adversarial_Headroom_Adjustment_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/verification-dashboard.html) |
| **Vol 34** | Adversarial SUE/PEACE 4-Agent Arena | `1,080`-tactic bank + 36 live calls: **`A0 46.73 -> A2 69.13`** (`+22.40 pp`), Premature Reveal **`66.7% -> 0.0%`**, Post-Hoc Escape **`44.4% -> 0.0%`**, SUE Lock-In **`+59.33 pp`** | `measured live` | [PDF](papers/pdf/34_Adversarial_Cross_Examination_SUE_PEACE_And_4Agent_Active_Target_Arena_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/adversarial-sue-arena.html) |
| **Vol 35** | Multimodal Forensics, `64K` Haystack & Inconclusive | Real binary/XML/image/prosody probes (`61.2 -> 97.8`), `33K-68.9K` Mid/Late recall **`0% -> 100%`**, Messy Inconclusive False Over-Accusation **`83.3% -> 0.0%`** | `measured live` | [PDF](papers/pdf/35_Multimodal_Forensics_64K_Long_Context_Haystack_And_Messy_Inconclusive_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/multimodal-haystack.html) |
| **Vol 36** | Paraphrase/Temp Stability, Live Filings & SME Kit | 30 stability calls (DeepSeek `0/5` paraphrase flips, `0/3` temp flips; Gemma `2/3` temp flips); live read-only SEC/FedReg/Court filings (**`+19.17`** pts on S.D. Fla. order); 24-packet blind SME workbook | `measured live` | [PDF](papers/pdf/36_Paraphrase_Stability_Real_Public_Filings_And_Blind_Human_SME_Protocol_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/blind-sme-workbook.html) |
| **Vol 37** | Real Weight-Level PIU SFT+DPO LoRA (Colab L4) | `Qwen2.5-3B-Instruct` Base **`70.13`** -> PIU-LoRA-DPO **`84.13`** (**`+14.00 [+9.89, +18.11]`**, `W/T/L 20/3/1`, `p = 0.0002`), Adverse Non-Tip-Off **`38.89% -> 100.00%`**, Zero-Shot Unseen Domain Packs **`+15.20`** (`6/6` wins); honest diagnosis of witness `N/A`-prior tradeoff (`0/14 -> 0/14` strict `<= 65w` while worst-case active reply tightened `144w -> 64w`) | `measured live` | [PDF](papers/pdf/37_Real_Weight_Level_PIU_Process_Reward_LoRA_DPO_Training_And_Base_Vs_Trained_Evaluation_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/trained-vs-base-weights.html) / [Adapter Card](benchmarks/piu_investigator_lora_dpo_v1_card.json) |

---

## Repository Structure

```text
piu-bench-openinvestigator/
|-- README.md                           # Flagship overview, 13-model leaderboard, cross-volume discovery matrix
|-- CITATION.cff / bibtex.bib           # Standardized software & dataset citation metadata
|-- LICENSE                             # Apache-2.0 (code/studios) + CC-BY-4.0 (schemas/docs/papers)
|-- REPRODUCE.sh                        # 1-command offline reproducibility & firewall audit ($0.00 spend)
|-- SHA256SUMS.txt                      # Byte-exact SHA-256 manifest for every published artifact
|-- config/
|   |-- release_manifest_grid.json      # Rule-01/Rule-02 declarative NodeGrid governing firewall & release gates
|   +-- verification_gate_grid.json     # Declarative NodeGrid governing the context-aware semantic scorer
|-- benchmarks/
|   |-- unified_leaderboard_summary.jsonl   # 72 normalized rows (13-model leaderboard + Qwen 4 + Vols 11-37)
|   |-- piu_investigator_lora_dpo_v1_card.json  # Vol 37 LoRA+DPO adapter config, telemetry & 114.25 MB SHA-256 pointer
|   |-- protocol_taxonomy.jsonl             # 63 harness, format, sector, emotional-gate & architecture schemas
|   |-- prompt_adjustment_changelog.json    # 12 versioned v1 -> v2 forensic prompt diffs (ADJ-01..12)
|   +-- external_offload_manifest.json      # Pointer-only SHA-256 manifest to 451,270 public legal transcripts
|-- governance/
|   |-- DATASHEET.md                    # Gebru et al. (2021) Datasheet for Datasets
|   |-- MODEL_AND_HARNESS_CARDS.md      # Mitchell et al. (2019) Model & Harness Evaluation Cards
|   +-- LICENSE_AND_PROVENANCE_POLICY.md    # Licensing, zero-contamination provenance firewall & ethical safeguards
|-- latex/
|   |-- main.tex                        # ArXiv / NeurIPS / ICLR LaTeX preprint source
|   +-- references.bib                  # 30 verified BibTeX references
|-- papers/
|   |-- INDEX.md                        # Complete index of all 22 public-safe Formal Lean monographs
|   |-- pdf/                            # 22 firewall-verified PDF monographs (Volumes 16 through 37)
|   +-- markdown/                       # 16 scrubbed Markdown source monographs
|-- docs/                               # GitHub Pages root (/docs on main, zero external CDNs)
|   |-- .nojekyll
|   |-- index.html                      # Flagship Formal-Lean interactive research portal
|   +-- studios/                        # 12 zero-CDN standalone interactive HTML studios
|-- src/
|   |-- grid_runtime.py                 # NodeGrid, GridLedger, ParameterBounds, Wilson & Bootstrap CIs
|   |-- scorer_grid_runtime.py          # Semantic-scorer configuration grid & cost-ledger primitives
|   |-- stats_engine.py                 # Exact Wilson 95% CI & 5,000-resample seeded bootstrap evaluator
|   |-- conformance_gates.py            # Rule-01 AST zero-magic-literal, Rule-02 naming, dash & wording gates
|   |-- semantic_scorer.py              # Vol 32 Context-Aware Directional & Clause-Sequencing Scorer
|   |-- privacy_firewall.py             # Fail-closed text + PyMuPDF PDF privacy/provenance/size/hash firewall
|   +-- latex_verifier.py               # LaTeX brace/environment & BibTeX cross-reference linter
|-- scripts/
|   +-- pre_publish_firewall.py         # Fail-closed CLI gate (firewall + node --check + AST + LaTeX)
+-- tests/
    +-- test_github_release.py          # Automated pytest verification suite
```

---

## Offline Reproducibility & Verification (`$0.00` Spend)

Run the full deterministic verification suite locally with zero cloud credentials or network access:

```bash
git clone https://github.com/Amarel-Taylor-Scott/piu-bench-openinvestigator.git
cd piu-bench-openinvestigator
./REPRODUCE.sh
```

`./REPRODUCE.sh` verifies:
1. **100.0% SHA-256 Checksum Parity** across `SHA256SUMS.txt`.
2. **Fail-Closed Privacy, Provenance & PDF Firewall** (`scripts/pre_publish_firewall.py`) scanning every text file AND every page of all 22 PDFs via PyMuPDF for zero raw PII, zero credentials, zero host paths, zero sealed benchmark leakage, zero forbidden Unicode dashes, zero external CDNs, and strict file/repo size bounds.
3. **Rule-01 AST Zero-Magic-Literal & Rule-02 Domain-Agnostic Naming Gates** across `src/*.py` and `config/*.json`.
4. **JavaScript Syntax Verification (`node --check`)** across `docs/index.html` and all 12 standalone studios in `docs/studios/`.
5. **LaTeX & BibTeX Preprint Cross-Reference Integrity** (`latex/main.tex` and `latex/references.bib`).
6. **Full `pytest` Suite** (`tests/test_github_release.py`).

---

## Governance, Ethics, and Citation

- **Datasheet (Gebru et al., 2021):** [governance/DATASHEET.md](governance/DATASHEET.md)
- **Model & Harness Cards (Mitchell et al., 2019):** [governance/MODEL_AND_HARNESS_CARDS.md](governance/MODEL_AND_HARNESS_CARDS.md)
- **Provenance & Ethical Safeguards:** [governance/LICENSE_AND_PROVENANCE_POLICY.md](governance/LICENSE_AND_PROVENANCE_POLICY.md)
- **LaTeX Preprint:** [latex/main.tex](latex/main.tex) | [latex/references.bib](latex/references.bib)
- **Papers Index (Volumes 16 to 37):** [papers/INDEX.md](papers/INDEX.md)

```bibtex
@misc{piubench_openinvestigator_2026,
  title        = {{PIU-Bench} and {OpenInvestigator}: Measuring and Solving Premature Investigative Under-Exploration Across Frontier {LLMs}, Harnesses, and Multimodal Forensics (v1.1)},
  author       = {{PIU-Bench and OpenInvestigator Research Program}},
  year         = {2026},
  month        = dec,
  howpublished = {GitHub Open-Science Repository and Interactive Studios},
  url          = {https://github.com/Amarel-Taylor-Scott/piu-bench-openinvestigator},
  note         = {Synthetic research derivatives (sme\_verified=false, admitted\_sealed\_benchmark\_increment=0)}
}
```
