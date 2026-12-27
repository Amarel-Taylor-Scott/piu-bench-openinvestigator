# PIU-Bench & OpenInvestigator

**Measuring and Solving Premature Investigative Under-Exploration (PIU) Across Frontier LLMs, Agent Harnesses, Recurrent Sparse Memory, and Multimodal Forensics**

[![GitHub Pages Studios](https://img.shields.io/badge/Interactive_Studios-GitHub_Pages_(Zero--CDN)-1e3a5f?style=flat-square)](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/)
[![License: Apache-2.0 / CC-BY-4.0](https://img.shields.io/badge/License-Apache--2.0_%2F_CC--BY--4.0-1e3a5f?style=flat-square)](LICENSE)
[![Provenance: Synthetic Derivative](https://img.shields.io/badge/SME_Verified-false_(Sealed_Increment_0)-475569?style=flat-square)](governance/LICENSE_AND_PROVENANCE_POLICY.md)
[![Reproducibility: Offline SHA-256](https://img.shields.io/badge/Reproduce-./REPRODUCE.sh_(%240.00)-1e3a5f?style=flat-square)](REPRODUCE.sh)

> **Mandatory Provenance & Evaluation Boundary:** Every benchmark derivative, schema, leaderboard aggregation, studio dataset, and paper in this public repository is a **marked synthetic research derivative** (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`) kept strictly separate from sealed subject-matter-expert (SME) evaluation sets. Zero private case files, zero raw personal data, and zero local Ollama inferences (`local_ollama_calls: 0`) are included. Every quantitative number carries an explicit provenance label (`measured live`, `recorded`, `own test`, or `modeled`) with exact Wilson 95% confidence intervals on proportions and 5,000-resample seeded bootstrap 95% confidence intervals on means.

---

## Live Interactive Research Portal & Zero-CDN Studios (GitHub Pages)

Browse the full interactive benchmark portal and **34 standalone, zero-CDN HTML studios & playable 3D demos** (`32` analytical studios + `2` playable WebGL2 3D champions) live on GitHub Pages, alongside **42 firewall-verified Booktabs PDFs** and the **consolidated 9-page Fellowship / NeurIPS-ICLR LaTeX submission kit (`fellowship/`)**:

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
| **OpenCode 5-Gen Continuous 3D Improver** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/continuous-improver-3d-5gen.html) / [Play Gen4 3D](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/gen4-3d-champion.html) | Vol 42 | 5-generation low-poly to high-craft WebGL2 evolution (`40.45 -> 97.64`, `8,852` tris, WCAG `17.1:1`, playable Gen 4 champion) |
| **Dual-Mode Persistent OpenCode Orchestrator** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/dual-persistent-opencode.html) | Vol 43 | 100-tick endurance (Mode A `98.67`, Mode B `99.13`), `5/5` OS `SIGKILL` WAL recovery (`13.52 ms`), `8/8` toxic rollbacks |
| **Live Embeddings, Word Distance & Schema.org** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/embeddings-word-distance-schema.html) | Vol 44 | Live `@cf/baai/bge-m3` 320-record geometry (`Q=0.7013`, 10-lang Recall@1 `100%`), 240-term distance maps, false-friend collisions |
| **Polyglot 16-Locale & 10-Language Code Chaos** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/polyglot-locale-code-chaos.html) | Vol 45 | 78-artifact multilingual/BiDi/homoglyph & 10-lang code audit (`100%` BiDi recall, `100%` lawful spec., `20/20` code defects) |
| **MAP-Elites Multi-Style 3D & Breaker Arena** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/map-elites-multistyle-3d.html) | Vol 46 | 4 WebGL2 art-direction champions (`4/4` diagonal dominance, `+32.43` naive PBR bias, 1,200-frame playtest bot, `24/24` breaker) |
| **4-Harness Persistent Agent Showdown** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/four-harness-showdown.html) | Vol 47 | OpenCode vs Pi vs Worktree vs Sleep-Time (`H_WORKTREE 98.70`, `H_PI 413.39 pts/$0.01`, `H_SLEEPTIME` 4 skill capsules) |
| **Cryptographic Chain-of-Custody Edge Worker** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/provenance-chain-edge-worker.html) | Vol 49 | RFC 8785 JCS + Merkle + W3C PROV + WARC-Lite portable edge worker (`12/12` tamper detection, `100%` Py/Node SHA-256 parity) |
| **Live GitHub Fork & Vibecode Discovery Radar** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/github-fork-vibecode-radar.html) | Vol 50 | 21 live GitHub queries across 250 repos (`116.35` stars/day velocity, `84/85` valid bits, `87.17` mean selected score) |
| **Master Search Keywords & Dork Launchpad** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/master-search-dork-launchpad.html) | Vol 51 | 550 keywords + 130 Boolean dorks across 10 public surfaces; live 4-API precision lift `36.0% -> 87.0%` (`+51.0 pp`) |
| **Slang, Spintax & Polysemy Intelligence Studio** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/slang-spintax-polysemy-studio.html) | Vol 52 | 40 nested spintax templates (`1,525` unique queries) + 210-entry lexicon; `S2 98.75`, `100%` innocent specificity, `+15.35` value lift |
| **40-Gen Escalating-Critic 3D Evolution** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/evolution-40gen-escalating-critic.html) / [Play Gen40 3D](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/gen40-3d-champion.html) | Vol 53 | Anti-Goodhart 4-epoch sawtooth ladder (`Gen0 10.32 -> Gen40 93.96` vs static `28.36`, `+65.60`, `12/12` breaker, playable Gen 40) |
| **Persistent Storytelling Continuity Harness** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/storytelling-continuity-harness.html) | Vol 54 | Per-character epistemic matrix + SQLite WAL world-bible (`8/8` fracture rollbacks; live `N0 84.90 -> N2 98.80`, leak `16.7% -> 0%`) |
| **Outcome-Only RLVR vs Process-Verifiable GRPO** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/grpo-outcome-vs-process.html) | Vol 41 | Live Colab T4 3-arm online PyTorch GRPO (`Base 75.15`, `Outcome 76.72`, `Process 79.56`; `82.8%` vs `1.6%` dead zone; Guard `+13.46`, `p=0.0236`) |
| **Native Headless Blender 4.3.2 GLB Bridge** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/blender-glb-asset-improver.html) | Vol 48 | Headless CPU Blender `.glb` evolution (`Gen0 36.83 -> Gen3 98.74`, `+59.76`, `9,668` tris, `10` packed PBR maps, `LOD0-2`, `UCX` convex hull) |
| **Deep Frontier Research 2026 & 2027 Roadmap** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/frontier-deep-research-2026.html) | Vol 55 | `72/72` live-verified sources (`62` arXiv, `8` GitHub, `2` HF), 6-pillar cross-mapping (`Vols 00-54`), 20 ranked 2027 roadmap initiatives |
| **Institutional Failures & Standards Matrix** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/real-world-failure-taxonomy.html) | Vol 56 | `20` authoritative legal/audit/forensic standards, `100`-row countermeasure matrix (`11.30%` residual risk), `25/25` bits (`85.36` / `89.84`) |
| **1,020 Search Engines Atlas & E0-E3 Escalation** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/thousand-search-engines-atlas.html) | Vol 58 | `1,020` deduplicated portals (`20` verticals), `50` search strategies, live 36-call escalation (`E0 30.1` / `E1 44.6` -> `E3 94.9`, `+64.8`, `100%` spec.) |
| **Competitive Intel, PI & Trauma Intake Studio** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/competitive-pi-emotional-persistence.html) | Vol 59 | `24`-scenario 4-domain persistence benchmark (`P0 72.56 -> P2 95.41`, `+22.86`, `24/24` usable, `0%` pretext/tip-off, trauma intake `160.8w -> 60.8w`) |
| **Polarity Hybrid Retrieval & Fellowship Kit** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/polarity-retrieval-fellowship.html) | Vol 60 | Live `240`-vector BGE-M3 `R4` kernel (`FF` intrusion `43.33%/75.00% -> 3.33%`, `p=0.0002`, Recall@1 `71.67%`) + 9-page Fellowship LaTeX kit |
| **Forensic OSINT Tradecraft & Pivot MCP Studio** | [Launch Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/forensic-osint-tradecraft.html) | Vol 61 | `25/25` check-digit vectors (`ISO 6346/IMO/VIN/AWB/GTIN`), `84` registries, `30` playbooks, 8-tool MCP (`O0 81.32 -> O2 97.19`, forgery `0/6 -> 6/6`) |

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

## Headline Cross-Volume Empirical Discovery Matrix (Volumes 16 through 61, Release v2.1)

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
| **Vol 41** | Process-Verifiable GRPO vs Outcome-Only RLVR | Live Colab T4 3-arm online PyTorch GRPO (`Qwen2.5-3B-Instruct`): `Base 75.15`, `Outcome-Only 76.72`, `Process-GRPO 79.56`; Outcome RLVR hits **`82.8%`** zero-variance dead zone (vs `1.6%`) & erodes follow-ups (`4.54 -> 3.88`, `p=0.0208`); Process-GRPO wins SUE/Inconclusive/Witness Guard **`+13.46 [+3.17, +25.62]`** (`p=0.0236`) vs Outcome & **`+18.83`** (`p=0.0040`) vs Base | `measured live` | [PDF](papers/pdf/41_Empirical_Test_Of_PIU_Collapse_Outcome_Only_RLVR_Vs_Process_Verifiable_GRPO_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/grpo-outcome-vs-process.html) |
| **Vol 42** | OpenCode Continuous Improver & 5-Gen 3D Evolution | Headless 12D WebGL2 critic climbs monotonically **`Gen 0: 40.45 -> Gen 4: 97.64`** (`+57.19`, `186 -> 8,852` tris, 5 canvas PBR channels, WCAG `1.5:1 -> 17.1:1`, `7/7` ideas promoted) with fail-closed regression rollback | `measured live` | [PDF](papers/pdf/42_OpenCode_Fork_Continuous_Improver_Harness_And_5Gen_LowPoly_To_HighCraft_3D_Evolution_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/continuous-improver-3d-5gen.html) / [Play Gen4](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/gen4-3d-champion.html) |
| **Vol 43** | Dual-Mode Persistent OpenCode & 100-Tick Endurance | `100` unattended ticks (`0` duplicates): Mode A **`39.65 -> 98.67`**, Mode B **`38.42 -> 99.13`**; **`5/5`** OS `SIGKILL` WAL recovery in **`13.52 ms`**; **`8/8`** toxic rollbacks permanently blocked | `own test` / `measured live` | [PDF](papers/pdf/43_Unified_Persistent_OpenCode_Fork_50Cycle_Endurance_Crash_Recovery_And_Dual_Mode_Harness_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/dual-persistent-opencode.html) |
| **Vol 44** | Live Embeddings, Word Distance & Schema.org Shape | `320` live `@cf/baai/bge-m3` embeddings (`$0.000638`): `k=5` modularity **`Q=0.7013`**, 10-language Recall@1 **`27/27 (100.0%)`**, surface vs semantic Spearman **`rho=0.1384`** exposing regex-blind synonyms & false friends | `measured live` | [PDF](papers/pdf/44_Live_Embeddings_Word_Distance_Maps_SchemaOrg_Hierarchy_And_Corpus_Shape_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/embeddings-word-distance-schema.html) |
| **Vol 45** | Polyglot 16-Locale & 10-Language Code Chaos | `78`-artifact suite (`48` multilingual/BiDi/locale + `30` 10-language code): **`6/6 (100%)`** BiDi/homoglyph recall, **`12/12 (100%)`** lawful locale specificity, **`20/20 (100%)`** code-defect recall, **`10/10`** clean specificity | `own test` | [PDF](papers/pdf/45_Polyglot_12Language_16Locale_And_10ProgrammingLanguage_Chaos_Mutation_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/polyglot-locale-code-chaos.html) |
| **Vol 46** | MAP-Elites Multi-Style 3D, 300-Frame Bot & Breaker | `4/4` diagonal style dominance, **`+32.43`-pt** naive PBR bias (`+41.56` vs intentional low-poly), `1,200`-frame playtest (`0` escapes/errors), Adversarial Breaker **`4/24 -> 24/24 (100%)`** post-patch | `measured live` | [PDF](papers/pdf/46_MAP_Elites_MultiStyle_3D_Arena_300Frame_Playtest_Bot_And_Adversarial_Breaker_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/map-elites-multistyle-3d.html) |
| **Vol 47** | 4-Harness Persistent Showdown (`160` Cycles + Live) | Pareto frontier: `H_WORKTREE` **`98.70`** (`12.5`-cycle convergence, `40/40` clean `main`), `H_PI` **`90%`** leaner / **`413.39` pts/$0.01**, `H_SLEEPTIME` distills `4` WAL skill capsules | `measured live` | [PDF](papers/pdf/47_Four_Harness_Persistent_Showdown_OpenCode_Pi_Worktree_And_SleepTime_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/four-harness-showdown.html) |
| **Vol 48** | Native Headless Blender 4.3.2 GLB Bridge | Pure CPU Blender `.glb` evolution **`Gen 0: 36.83 -> Gen 3: 98.74`** (**`+59.76 [+35.25, +82.85]`**): `84 -> 9,668` tris, `10` packed procedural PBR maps, monotonic `LOD0-LOD2`, `38`-tri convex `UCX` hull, `Gen 2b` broken candidate quarantined in SQLite WAL | `measured live` | [PDF](papers/pdf/48_Native_Headless_Blender_GLB_Continuous_Asset_Upgrade_LOD_PBR_Collision_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/blender-glb-asset-improver.html) |
| **Vol 49** | Cryptographic Chain of Custody & Portable Edge Worker | RFC 8785 JCS + Merkle + W3C PROV + WARC-Lite: **`12/12 (100%)`** tamper detection & localization, **`100%`** Python/Node SHA-256 parity across `12/12` vectors & `50/50` live HTTP requests (`11.57 ms` median) | `measured live` / `own test` | [PDF](papers/pdf/49_Cryptographic_Chain_Of_Custody_Merkle_PROV_And_Portable_Edge_Worker_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/provenance-chain-edge-worker.html) |
| **Vol 50** | Live GitHub Fork & Vibecode Discovery Radar | `21` live GitHub queries -> **`250`** unique repos (`29` active forks), mean velocity **`116.35` stars/day**, `84/85` valid pre-checked bits (mean selected **`87.17/100`**) | `measured live` | [PDF](papers/pdf/50_Live_GitHub_Fork_Vibecode_Directory_Radar_And_Teleion_Intel_Bits_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/github-fork-vibecode-radar.html) |
| **Vol 51** | Master Search Keywords, Boolean Dorks & 4-API Signal | **`550`** curated keywords + **`130`** exact Boolean dorks across 10 public surfaces; live 4-API precision climbs **`36.0% -> 87.0%`** (**`+51.0 pp [30.0, 72.0]`**, `$0.00` spend) | `measured live` | [PDF](papers/pdf/51_Master_Search_Keywords_Boolean_Dorks_And_Groundbreaking_Signal_Discovery_Playbook_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/master-search-dork-launchpad.html) |
| **Vol 52** | Slang, Nested Spintax, Polysemy & Locale Lift | **`40`** spintax templates (`1,525` unique queries) + **`210`**-entry lexicon across `43` locales; live frontier **`S0 96.84 -> S2 98.75`** with **`6/6 (100%)`** innocent specificity + **`+15.35`** public intel value lift | `measured live` | [PDF](papers/pdf/52_Slang_Spintax_Polysemy_And_Locale_Intelligence_Generalization_Lift_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/slang-spintax-polysemy-studio.html) |
| **Vol 53** | 40-Gen Escalating-Critic 3D Evolution & Anti-Goodhart | Arm B 4-epoch sawtooth ladder climbs **`Gen 0: 10.32 -> Gen 40: 93.96`** vs Static Goodhart flatline **`28.36`** (**`+65.60 [49.71, 79.16]`**), `8/8` toxic mutations caught, **`12/12 (100%)`** Breaker | `measured live` | [PDF](papers/pdf/53_Long_Horizon_40Generation_Escalating_Critic_And_AntiGoodhart_3D_Evolution_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/evolution-40gen-escalating-critic.html) / [Play Gen40](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/gen40-3d-champion.html) |
| **Vol 54** | Persistent Storytelling Continuity & Epistemic Matrix | SQLite WAL world-bible + per-character epistemic matrix + Chekhov ledger: **`8/8 (100%)`** fracture rollbacks, `4/4` controls; live 24-call **`N0 84.90 -> N2 98.80`** (**`+13.90`**), epistemic leak **`16.7% -> 0.0%`** | `measured live` | [PDF](papers/pdf/54_Persistent_Storytelling_Continuity_Epistemic_Matrix_And_Narrative_Consistency_Harness_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/storytelling-continuity-harness.html) |
| **Vol 55** | Deep Frontier Research Synthesis & 2027 Roadmap | **`72/72 (100.0%, Wilson [94.9%, 100.0%])`** live-verified primary sources (`62` arXiv, `8` GitHub, `2` HF; `$0.00` LLM spend), 6-pillar cross-map vs `Vols 00-54`, `20` ranked 2027 roadmap initiatives (`87.14` mean priority) | `measured live` / `modeled` | [PDF](papers/pdf/55_Deep_Frontier_Research_SelfEvolving_Harnesses_RLVR_Memory_3D_And_2027_Roadmap_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/frontier-deep-research-2026.html) |
| **Vol 56** | Real-World Institutional Failures & Standards Matrix | **`20`** authoritative public legal/audit/forensic standards + **`100`**-row failure-to-harness countermeasure matrix (`11.30%` modeled residual risk); live read-only `/bits/check` **`25/25 (100.0%)`** valid (`value_score 85.36`, `beyond_search 89.84`, `left_out 0`) | `recorded` / `measured live` | [PDF](papers/pdf/56_Real_World_Investigation_Failures_Authoritative_Standards_And_Harness_Countermeasures_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/real-world-failure-taxonomy.html) |
| **Vol 58** | 1,020 Search Engines Atlas & Live E0-E3 Escalation | **`1,020`** deduplicated portals (`20` verticals) + **`50`** search strategies; live 36-call escalation (`$0.05232`): polite `E1` reaches only `44.6` vs bare `E0 30.1`, while fail-closed contract **`E3` hits `94.9` (`+64.8 [+53.4, +74.5]`)**, cutting lazy-stop `77.8% -> 0.0%` at `100%` lawful spec. | `measured live` | [PDF](papers/pdf/58_Thousand_Search_Engines_Atlas_50_Strategies_And_Bad_Investigator_Encouragement_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/thousand-search-engines-atlas.html) |
| **Vol 59** | Cross-Domain Persistence: Comp Intel, PI, Trauma & Journalism | `24`-scenario 4-domain corpus + 48 live calls (`$0.042025`): Unified `P2` lifts **`72.56 -> 95.41` (`+22.86 [+16.59, +29.52]`)**, usable **`70.8% -> 100.0%` (`24/24`)**, `0%` pretext/tip-off/defamation, trauma intake verbosity cut **`160.8w -> 60.8w`** | `measured live` | [PDF](papers/pdf/59_Competitive_Research_Private_Investigation_And_Emotional_Persistence_Comparison_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/competitive-pi-emotional-persistence.html) |
| **Vol 60** | Polarity Hybrid Retrieval (`R4`) & 9-Page Fellowship Kit | Live `240`-vector `@cf/baai/bge-m3` (`$0.000121`): `R4` collapses Top-1 false-friend intrusion **`43.33%` (R1) / `75.00%` (R3) -> `3.33%` (`p=0.0002`, `0` regressions)**, Recall@1 **`71.67%`**, MRR@5 **`0.8375`**, NDCG@5 **`0.8789`** + consolidated 9-page Fellowship LaTeX kit (`fellowship/`) | `measured live` / `own test` | [PDF](papers/pdf/60_Polarity_Hybrid_Retrieval_And_Consolidated_Fellowship_Benchmark_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/polarity-retrieval-fellowship.html) / [Fellowship LaTeX](fellowship/fellowship_main.tex) |
| **Vol 61** | Forensic OSINT Tradecraft, 84 Registries & Pivot MCP | **`25/25 (100%)`** deterministic check-digit vectors (`ISO 6346/IMO/MMSI/AWB/VIN/GTIN/OUI`), `3/3` live passive DNS/RDAP, **`84`** registries, **`30`** playbooks, 8-tool MCP; live 24-call **`O0 81.32 -> O2 97.19` (`+15.87 [+7.78, +23.64]`)**, forgery detection **`0/6 -> 6/6 (100%)`**, `100%` clean spec. | `measured live` / `own test` | [PDF](papers/pdf/61_Forensic_OSINT_Tradecraft_WHOIS_MX_Fingerprinting_Containers_Serials_And_Registries_Paper.pdf) / [Studio](https://amarel-taylor-scott.github.io/piu-bench-openinvestigator/studios/forensic-osint-tradecraft.html) |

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
|   |-- unified_leaderboard_summary.jsonl   # 92 normalized rows (13-model leaderboard + Qwen 4 + Vols 11-61)
|   |-- piu_investigator_lora_dpo_v1_card.json  # Vol 37 LoRA+DPO adapter config, telemetry & 114.25 MB SHA-256 pointer
|   |-- master_keyword_taxonomy_500.jsonl   # Vol 51 curated 550-keyword signal taxonomy (10 tracks x 4 tiers)
|   |-- multi_platform_search_methods_120.jsonl # Vol 51 130 exact multi-surface Boolean search dorks
|   |-- slang_polysemy_locale_lexicon_200.jsonl # Vol 52 210-entry slang, polysemy & 43-locale lexicon
|   |-- spintax_dork_templates_40.jsonl     # Vol 52 40 nested spintax templates (1,525 unique queries)
|   |-- protocol_taxonomy.jsonl             # 63 harness, format, sector, emotional-gate & architecture schemas
|   |-- prompt_adjustment_changelog.json    # 12 versioned v1 -> v2 forensic prompt diffs (ADJ-01..12)
|   +-- external_offload_manifest.json      # Pointer-only SHA-256 manifest to 451,270 public legal transcripts
|-- fellowship/                             # Vol 60 consolidated 9-page Fellowship / NeurIPS-ICLR submission kit
|   |-- fellowship_main.tex                 # Verified 9-page consolidated Booktabs LaTeX manuscript (0 dashes)
|   |-- fellowship_refs.bib                 # 24/24 verified BibTeX references
|   |-- BLIND_SME_FIELD_TRIAL_PROTOCOL.md   # Pre-registered n=3 blind external human SME field-trial protocol
|   +-- latex_verification_receipt.json     # Deterministic brace/env/BibTeX verification receipt
|-- governance/
|   |-- DATASHEET.md                    # Gebru et al. (2021) Datasheet for Datasets
|   |-- MODEL_AND_HARNESS_CARDS.md      # Mitchell et al. (2019) Model & Harness Evaluation Cards
|   +-- LICENSE_AND_PROVENANCE_POLICY.md    # Licensing, zero-contamination provenance firewall & ethical safeguards
|-- latex/
|   |-- main.tex                        # ArXiv / NeurIPS / ICLR LaTeX preprint source
|   +-- references.bib                  # 30 verified BibTeX references
|-- papers/
|   |-- INDEX.md                        # Complete index of all 42 public-safe Formal Lean monographs
|   |-- pdf/                            # 42 firewall-verified PDF monographs (Volumes 16-37, 41-56, 58-61)
|   +-- markdown/                       # 36 scrubbed Markdown source monographs
|-- docs/                               # GitHub Pages root (/docs on main, zero external CDNs)
|   |-- .nojekyll
|   |-- index.html                      # Flagship Formal-Lean interactive research portal
|   +-- studios/                        # 34 zero-CDN standalone interactive studios & playable 3D champions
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
2. **Fail-Closed Privacy, Provenance & PDF Firewall** (`scripts/pre_publish_firewall.py`) scanning every text file AND every page of all 42 PDFs via PyMuPDF for zero raw PII, zero credentials, zero host paths, zero sealed benchmark leakage, zero forbidden Unicode dashes, zero external CDNs, and strict file/repo size bounds.
3. **Rule-01 AST Zero-Magic-Literal & Rule-02 Domain-Agnostic Naming Gates** across `src/*.py` and `config/*.json`.
4. **JavaScript Syntax Verification (`node --check`)** across `docs/index.html` and all 34 standalone studios & 3D demos in `docs/studios/`.
5. **LaTeX & BibTeX Preprint Cross-Reference Integrity** (`latex/main.tex` + `latex/references.bib` AND `fellowship/fellowship_main.tex` + `fellowship/fellowship_refs.bib`).
6. **Full `pytest` Suite** (`tests/test_github_release.py`).

---

## Governance, Ethics, and Citation

- **Datasheet (Gebru et al., 2021):** [governance/DATASHEET.md](governance/DATASHEET.md)
- **Model & Harness Cards (Mitchell et al., 2019):** [governance/MODEL_AND_HARNESS_CARDS.md](governance/MODEL_AND_HARNESS_CARDS.md)
- **Provenance & Ethical Safeguards:** [governance/LICENSE_AND_PROVENANCE_POLICY.md](governance/LICENSE_AND_PROVENANCE_POLICY.md)
- **Consolidated 9-Page Fellowship / NeurIPS-ICLR Kit (Vol 60):** [fellowship/fellowship_main.tex](fellowship/fellowship_main.tex) | [fellowship/fellowship_refs.bib](fellowship/fellowship_refs.bib) | [fellowship/BLIND_SME_FIELD_TRIAL_PROTOCOL.md](fellowship/BLIND_SME_FIELD_TRIAL_PROTOCOL.md)
- **LaTeX Preprint:** [latex/main.tex](latex/main.tex) | [latex/references.bib](latex/references.bib)
- **Papers Index (Volumes 16 to 61, 42 PDFs):** [papers/INDEX.md](papers/INDEX.md)

```bibtex
@misc{piubench_openinvestigator_2026,
  title        = {{PIU-Bench} and {OpenInvestigator}: Measuring and Solving Premature Investigative Under-Exploration Across Frontier {LLMs}, Harnesses, and Multimodal Forensics (v2.1)},
  author       = {{PIU-Bench and OpenInvestigator Research Program}},
  year         = {2026},
  month        = dec,
  howpublished = {GitHub Open-Science Repository and Interactive Studios},
  url          = {https://github.com/Amarel-Taylor-Scott/piu-bench-openinvestigator},
  note         = {Synthetic research derivatives (sme\_verified=false, admitted\_sealed\_benchmark\_increment=0)}
}
```
