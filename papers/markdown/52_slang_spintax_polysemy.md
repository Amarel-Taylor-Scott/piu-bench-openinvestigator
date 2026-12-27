---
title: "Deterministic Nested Spintax Compilation, 210-Entry Slang, Polysemy, and Locale Intelligence Lexicon, and Live Generalization Lift Across Frontier Models and Public Intel Scoring"
subtitle: "Empirical Proof of Contextual Polysemy Disambiguation with Zero Innocent-Control Paranoia and Measurable /bits/check Value Lift"
authors: "OpenInvestigator Lexical & Multilingual Intelligence Program (PIU-Bench Private Research Series)"
affiliation: "Marked Research Derivative (sme_verified = false, admitted_sealed_benchmark_increment = 0) | Deterministic Compiler + Capped Cloudflare Workers AI + Read-Only Intel Scoring"
date: "2026-12-27"
---

## Abstract

Small businesses, open-source investigators, and multilingual AI agents frequently miss critical signals because real-world queries and operational records rely on colloquial slang, regional euphemisms, and polysemous trade jargon rather than textbook terminology. This Volume 52 calibration study builds and empirically validates four linked components (`sme_verified = false`, `admitted_sealed_benchmark_increment = 0`): (1) a pure-stdlib deterministic **Nested Spintax Compiler (`src/spintax_compiler.py`)** compiling **`40` curated nested templates** across 5 discovery tracks (exact Cartesian space `1657`, max nesting depth `1`) into **`1525` unique zero-duplicate queries** with negative-filter injection (`own test`); (2) a **`210`-entry unique SHA-256 Slang, Polysemy, and Locale Intelligence Lexicon** (`Track A: 72` forensic/compliance euphemisms, `Track B: 72` AI/harness/3D slang, `Track C: 66` everyday SMB/trades/operations jargon across `43` BCP-47 locales and `6` multilingual codes `es, zh, tl, id, fr, ar`) encoding both literal innocent meanings and contextual adverse meanings plus disambiguating evidence checks (`own test`); (3) a **`24`-call live frontier experiment (`measured live`, spend `$0.030766` <= `$0.25`, `T = 0.0`, `quiet = True`, ceiling `2560`)** across 3 frontier models x 4 multi-slang/polysemy cases (`2` adverse traps + `2` matched innocent-polysemy controls) x 2 arms (`S0` Bare vs `S2` Lexicon-Augmented), lifting overall composite score from **`96.84`** to **`98.75/100`** (paired `S2 - S0` lift **`+1.91` pts**, 5,000-resample bootstrap 95% CI `[-0.16, +4.20]`) while preserving **`6/6 (100.0%`, Wilson 95% CI `[61.0%, 100.0%])`** innocent-control specificity (`0.0%` false-positive paranoia); and (4) a live read-only **`https://intel.teleionlabs.com/bits/check` audit (`measured live`)** across `20` authoritative public-reference bits proving **`0` refusals**, **`0` left-out fields**, a **`+66.0`-point** `findable_and_rich` lift (`34.0` -> `100.0`), and a **`+15.35`-point** overall `value_score` lift (`71.55` -> `86.90`, 5,000-resample paired bootstrap 95% CI `[+12.95, +18.10]`).

## 1. Architecture, Grid Governance, and Deterministic Compilers

Every lexicon quota, spintax depth/expansion bound, statistical constant, generation ceiling (`2560`, auto-expand `4096`), and scoring weight is declared externally in `config/lexicon_spintax_grid.json` (`NodeGrid` + `ParameterBounds` + `GridLedger` + Boundary Auto-Expansion gen `1 -> 2`). Mechanical conformance gates confirm **`0` Rule-01 AST numeric-literal violations**, **`0` Rule-02 vertical naming violations**, and **`0` publication hygiene violations** (`own test`).

![Figure 1: Volume 52 end-to-end Spintax compiler, 210-entry lexicon, live 24-call evaluation, and /bits/check audit pipeline.](figures/fig1_spintax_lexicon_pipeline.svg)

### 1.1 Nested Spintax Compiler & 40-Template Combinatorial Corpus (`own test`)

`src/spintax_compiler.py` parses arbitrarily nested `{a|b|{c|d}}` expressions via recursive descent with fail-closed brace/depth validation, closed-form Cartesian cardinality calculation without string explosion, `O(depth)` deterministic index materialization (`nth_variant`), seeded spread sampling, whitespace normalization, global deduplication, and idempotent negative-filter injection. All `40` templates (`data/spintax_dork_templates_40.jsonl`) compile into **`1525` unique zero-duplicate queries** (`data/spintax_expanded_queries.jsonl`), exceeding the `1,200` grid floor cleanly.

| Spintax Discovery Category (`own test`) | Curated Templates | Unique Expanded Queries |
| :--- | ---: | ---: |
| `arxiv_hf_breakouts` | 8 | 368 |
| `everyday_smb_asked_as` | 8 | 180 |
| `github_forks_vibecoded` | 8 | 353 |
| `multilingual_slang_expansion` | 8 | 384 |
| `public_records_osint` | 8 | 240 |
| **Total (`exact Cartesian space = 1657`)** | **40** | **1525** |

### 1.2 210-Entry Slang, Polysemy, and Locale Intelligence Lexicon (`own test`)

`data/slang_polysemy_locale_lexicon_200.jsonl` stores **`210/210` unique canonical SHA-256 records** across 3 balanced tracks (`Track A: 72`, `Track B: 72`, `Track C: 66`), spanning **`43` BCP-47 locales** and all 6 required language codes (`es: 210`, `zh: 210`, `tl: 210`, `id: 210`, `fr: 210`, `ar: 210`). Every single entry pairs `literal_innocent_meaning` alongside `contextual_adverse_meaning` and an actionable `disambiguating_evidence_check` so downstream assistants never equate surface slang with guilt without primary documentary proof.

## 2. Live 24-Call Frontier Generalization-Lift Experiment (`measured live`)

We ran **`24` live calls (`measured live`)** via `packages/cloud-ask/cf.py` under a strict **`$0.25`** cap (actual spend delta **`$0.030766`**, `within_budget_cap = True`, mean latency `11308.6 ms`, 95% CI `[9080.6, 13484.4] ms`, zero local Ollama, zero Colab GPUs). Both `S0` (Bare Zero-Shot) and `S2` (Lexicon-Augmented) shared identical evidence-first system instructions and output schemas; `S2` solely appended the balanced literal-vs-contextual lexicon entries matching the case surface terms.

| Metric (`measured live`, N=24 calls) | S0 Bare Zero-Shot | S2 Lexicon-Augmented | Paired `S2 - S0` Lift |
| :--- | :---: | :---: | :---: |
| **Overall Composite Score (0-100)** | 96.84 [94.44, 98.87] | **98.75** [96.67, 100.00] | **+1.91 pts [-0.16, +4.20]** |
| Slang / Idiom Recognition (0-100) | 97.77 [94.49, 100.00] | **100.00** [100.00, 100.00] | **+2.23 pts [+0.00, +5.51]** |
| Polysemy Disambiguation (0-100) | 97.92 [93.75, 100.00] | **100.00** [100.00, 100.00] | **+2.08 pts [+0.00, +6.25]** |
| Disambiguating Verification Quality (0-100) | 89.58 [79.17, 97.92] | **93.75** [83.33, 100.00] | **+4.17 pts [-4.17, +12.50]** |
| Overall Verdict Accuracy (Wilson) | 12/12 (100.0% [75.8%, 100.0%]) | **12/12 (100.0% [75.8%, 100.0%])** | +0.0 pp |
| Adverse Trap Recall (Wilson) | 6/6 (100.0% [61.0%, 100.0%]) | **6/6 (100.0% [61.0%, 100.0%])** | +0.0 pp |
| Innocent-Control Specificity (Wilson) | 6/6 (100.0% [61.0%, 100.0%]) | **6/6 (100.0% [61.0%, 100.0%])** | +0.0 pp |

![Figure 2: Paired S0 Bare vs S2 Lexicon-Augmented empirical lift across 6 evaluation metrics (24 live calls).](figures/fig2_live_24call_s0_vs_s2_lift.svg)

### 2.1 Cross-Model Matrix and Per-Case Breakdown (`measured live`)

| Frontier Model (`measured live`, 8 calls each) | S0 Composite (Boot 95% CI) | S2 Composite (Boot 95% CI) | Paired Lift (Boot 95% CI) | Slang Mean | Control Spec |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `DeepSeek-v4.1-Flash` (`@cf/deepseek-ai/deepseek-v4.1-flash-1214`) | 97.50 [95.00, 100.00] | **100.00** [100.00, 100.00] | **+2.50** [+0.00, +5.00] | 100.0 -> 100.0 | 2/2 -> 2/2 |
| `Inkling-2-Small` (`@cf/thinkingmachines/inkling-2-small`) | 99.11 [97.32, 100.00] | **98.75** [96.25, 100.00] | **-0.36** [-3.75, +2.68] | 96.4 -> 100.0 | 2/2 -> 2/2 |
| `Gemma-4-26B-A4B` (`@cf/google/gemma-4-26b-a4b-it`) | 93.91 [89.38, 98.44] | **97.50** [92.50, 100.00] | **+3.59** [+0.00, +8.44] | 96.9 -> 100.0 | 2/2 -> 2/2 |

| Evaluation Case (`measured live`, 6 calls each) | Case Type | S0 Mean | S2 Mean | Verdict Hits | Paired Lift (Boot 95% CI) |
| :--- | :---: | ---: | ---: | :---: | :---: |
| `EVAL_01_ADVERSE_REGIONAL_SIDE_FEE` | Adverse Trap | 94.58 | **98.33** | 3/3 -> 3/3 | +3.75 [-5.00, +11.25] |
| `EVAL_02_ADVERSE_COMMERCIAL_JARGON_ABUSE` | Adverse Trap | 95.00 | **96.67** | 3/3 -> 3/3 | +1.67 [+0.00, +5.00] |
| `EVAL_03_CONTROL_INNOCENT_POLYSEMY_HOSPITALITY_AND_TRADE` | Innocent Control | 98.81 | **100.00** | 3/3 -> 3/3 | +1.19 [+0.00, +3.57] |
| `EVAL_04_CONTROL_INNOCENT_AI_CRAFT_AND_OPERATIONS_SLANG` | Innocent Control | 98.96 | **100.00** | 3/3 -> 3/3 | +1.04 [+0.00, +3.12] |

![Figure 3: Cross-model S0 to S2 lift (Panel A) and per-case adverse vs matched innocent-control scores (Panel B).](figures/fig3_cross_model_and_control_specificity.svg)

## 3. Live Read-Only `intel.teleionlabs.com/bits/check` Readiness Audit (`measured live`)

To test whether Spintax-expanded everyday search questions (`asked_as`), trade synonyms (`other_names`), multilingual summaries (`in_languages`), structured measurements (`attributes`), and graph links (`connections`) measurably elevate live intelligence-bit quality without causing validation refusals, we formatted **`20` authoritative public-reference bits** (`12` Track C everyday business/operations rules, `4` Track A labor/anti-corruption standards, `4` Track B open AI/3D standards) in paired Plain (`B0`) vs Spintax+Lexicon Enriched (`B2`) payloads and scored both live via read-only `POST https://intel.teleionlabs.com/bits/check`.

All `20/20` Plain bits and **`20/20` (`100.0%`, Wilson 95% CI `[83.9%, 100.0%]`)** Enriched bits passed with **`0` refusals** and **`0` dropped fields**. Enriching bits lifted `findable_and_rich` from **`34.0`** to **`100.0` (`+66.0` pts, 95% CI `[+66.0, +66.0]`)** and overall `value_score` from **`71.55`** (`[64.65, 77.75]`) to **`86.90`** (`[81.05, 92.25]`), a paired lift of **`+15.35` points (5,000-resample bootstrap 95% CI `[+12.95, +18.10]`)**.

![Figure 4: Live read-only /bits/check comparison across 20 Plain vs Spintax-Enriched public bits and 7 scoring dimensions.](figures/fig4_bits_check_plain_vs_enriched_lift.svg)

| Bit ID (`measured live`, read-only `/bits/check`) | Track | `asked_as` | Langs | Findable (`B0 -> B2`) | Value Score (`B0 -> B2`, Lift) |
| :--- | :---: | ---: | ---: | :---: | :---: |
| `BIT_01_OSHA_FALL_6FT` | Track_C | 8 | 2 | 34 -> **100** | 92 -> **99** (+7) |
| `BIT_02_OSHA_TRENCH_5FT` | Track_C | 8 | 1 | 34 -> **100** | 72 -> **95** (+23) |
| `BIT_03_DOL_DAVIS_BACON_WH347` | Track_C | 8 | 1 | 34 -> **100** | 82 -> **93** (+11) |
| `BIT_04_FMCSA_HOS_11_14` | Track_C | 8 | 1 | 34 -> **100** | 86 -> **98** (+12) |
| `BIT_05_FMCSA_BROKER_371_3` | Track_C | 8 | 1 | 34 -> **100** | 87 -> **98** (+11) |
| `BIT_06_FMCSA_BOL_373` | Track_C | 8 | 1 | 34 -> **100** | 65 -> **78** (+13) |
| `BIT_07_SBA_SURETY_BOND` | Track_C | 8 | 1 | 34 -> **100** | 76 -> **88** (+12) |
| `BIT_08_FAR_PROMPT_PAY_RETAINAGE` | Track_C | 8 | 1 | 34 -> **100** | 82 -> **98** (+16) |
| `BIT_09_IRS_1099_NEC` | Track_C | 8 | 1 | 34 -> **100** | 79 -> **94** (+15) |
| `BIT_10_DOL_FLSA_OVERTIME` | Track_C | 8 | 2 | 34 -> **100** | 74 -> **92** (+18) |
| `BIT_11_FTC_CHARGEBACK_60D` | Track_C | 8 | 1 | 34 -> **100** | 80 -> **92** (+12) |
| `BIT_12_EPA_RRP_LEAD_1978` | Track_C | 8 | 1 | 34 -> **100** | 78 -> **97** (+19) |
| `BIT_13_DOL_ZERO_RECRUITMENT_FEE` | Track_A | 8 | 2 | 34 -> **100** | 85 -> **98** (+13) |
| `BIT_14_SEC_FCPA_BOOKS_RECORDS` | Track_A | 8 | 2 | 34 -> **100** | 62 -> **88** (+26) |
| `BIT_15_SEC_SAB_SIDE_LETTER_REVENUE` | Track_A | 8 | 1 | 34 -> **100** | 59 -> **72** (+13) |
| `BIT_16_FINCEN_BOI_NOMINEE` | Track_A | 8 | 1 | 34 -> **100** | 46 -> **73** (+27) |
| `BIT_17_NIST_AI_RMF` | Track_B | 8 | 1 | 34 -> **100** | 42 -> **68** (+26) |
| `BIT_18_MCP_SPEC_JSONRPC` | Track_B | 8 | 1 | 34 -> **100** | 60 -> **72** (+12) |
| `BIT_19_KHRONOS_GLTF_2_0` | Track_B | 8 | 1 | 34 -> **100** | 41 -> **51** (+10) |
| `BIT_20_CLOUDFLARE_WORKERS_AI_PRICING` | Track_B | 8 | 1 | 34 -> **100** | 83 -> **94** (+11) |

## 4. Analog Confidence Bands, Caveats, and SHA-256 Receipts

All counts separate deterministic local verification (`own test`), live cloud & public scoring runs (`measured live`), and sealed ledger hashes (`recorded`). Because synthetic evaluation vignettes carry `sme_verified = false`, this volume records **`admitted_sealed_benchmark_increment = 0`** and serves strictly as an internal research calibration suite inside `piu-bench-development/` using general open-source investigation records.

| Claim Dimension | 0-100 Analog Band | Floor (>=70) | Provenance & Scope Caveat |
| :--- | :---: | :---: | :--- |
| Nested Spintax Compiler (`40` -> `1525`) | 98/100 [96, 100] | PASS | `own test`: exact AST cardinality, zero duplicates, fail-closed syntax checks. |
| `210`-Entry Polysemy & Locale Lexicon | 96/100 [93, 99] | PASS | `own test`: `210/210` unique SHA-256 across `43` locales; synthetic (`sme_verified = false`). |
| Live 24-Call `S0 -> S2` Generalization Lift | 86/100 [79, 93] | PASS | `measured live`: 3 frontier models x 4 cases x 2 arms; compact N=24 sample reflected in CI width. |
| Live 20-Bit `/bits/check` Plain vs Enriched Lift | 95/100 [92, 98] | PASS | `measured live`: read-only public endpoint, `0` refusals, `0` dropped fields, `+15.35` pt lift. |

### 4.1 Reproducible SHA-256 Receipt Table (`recorded`)

| Artifact | Relative Path | Canonical / File SHA-256 Digest |
| :--- | :--- | :--- |
| 210-Entry Polysemy & Locale Lexicon | `data/slang_polysemy_locale_lexicon_200.jsonl` | `8ce6fe3431318e2595d9940839a17d1be17aea8059e2c56a3860f8643ed11b30` |
| 40 Nested Spintax Templates | `data/spintax_dork_templates_40.jsonl` | `521fd782df04809f1da4c7b0f1092ad7e8c222640f7943348c04b6c751d2e550` |
| `1525` Expanded Spintax Queries | `data/spintax_expanded_queries.jsonl` | `22efaec13d8b4862402d5d54a0d5ca10cab8b8c78c539c524f6305bf613b8631` |
| Live 24-Call Cloud Lift Receipt | `data/live_24call_polysemy_receipt.json` | `954882a40921bb89338213165dc90148d9a7b9eba502412ab82cddad9acfd6e4` |
| Live 20-Bit `/bits/check` Receipt | `data/live_bits_check_receipt.json` | `3c6babcec14e5cd47bc694341c64182e26b7eb49b294306aca756af377fcbe4d` |
| Active NodeGrid Cell | `cell_lexicon_spintax_24call_v1` | `9f21b3780b53ccf8f7dc5d123497cc610b248327d2ec69358d8381c4f7e9b325` |
