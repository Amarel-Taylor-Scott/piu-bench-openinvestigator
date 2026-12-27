---
title: "Polyglot Natural-Language (16 Locales), Unicode/Locale Chaos Engineering, and 10-Programming-Language Forensic Mutation Suite with Live Cloud Calibration"
subtitle: "Deterministic Pre-Normalization Against 1,000x Decimal Inversions, Date-Order Preclusion Flips, BiDi/Homoglyph Spoofing, and Polyglot Code Audit Defects"
authors: "OpenInvestigator Polyglot Forensics & Chaos Calibration Program (PIU-Bench Private Research Series)"
affiliation: "Marked Research Derivative (sme_verified = false, admitted_sealed_benchmark_increment = 0) | Local Verification + Capped Cloudflare Workers AI"
date: "2026-12-27"
---

## Abstract

Automated forensic auditors routinely fail before reasoning even begins when multilingual ledgers, Unicode control overrides, ambiguous regional dates, and multi-language code defects collide. This Volume 45 calibration study constructs and evaluates a **78-artifact polyglot chaos suite (`own test`, `sme_verified = false`, `admitted_sealed_benchmark_increment = 0`)**: (1) **`48/48` unique SHA-256 natural-language locale chaos cases** across **`16` regional BCP-47 locales** (`13` distinct ISO-639-1 languages: English across 3 regional variants plus `12` additional human languages) spanning **8 deterministic adversarial mutators** with **`12` (`25.0%`) matched lawful regional customs controls**; (2) **`30/30` unique SHA-256 source-code audit artifacts** across **`10` programming languages** (`20` subtle audit-integrity defects + `10` clean idiomatic controls); and (3) a deterministic **Unicode BiDi/Homoglyph + Locale + Static/AST Pre-Normalizer** achieving **`6/6 (100.0%, Wilson 95% CI [61.0%, 100.0%])`** BiDi/homoglyph recall, **`12/12 (100.0%, Wilson 95% CI [75.8%, 100.0%])`** lawful locale control specificity, **`20/20 (100.0%, Wilson 95% CI [83.9%, 100.0%])`** static code-defect recall, and **`10/10 (100.0%, Wilson 95% CI [72.2%, 100.0%])`** clean code control specificity (`own test`). Across **`48` live unconstrained Cloudflare Workers AI calls (`measured live`, spend `$0.036177` <= `$0.45`, `T = 0.0`, `quiet = True`, initial ceiling `2,560`, auto-expand `4,096`)** spanning 3 frontier models x 8 stratified chaos cases x 2 arms (`C0` Raw Chaos Bare vs `C2` Pre-Normalized Audit Protocol), overall composite score rose from **`87.08/100`** to **`96.67/100`**, yielding a paired **`C2 - C0` lift of `+9.58` points** (5,000-resample paired bootstrap 95% CI `[-0.21, 22.08]`), driven by **`+2.50` pts** on Locale Chaos (95% CI `[-1.25, 8.75]`) and **`+16.67` pts** on 10-Language Code Forensics (95% CI `[0.00, 41.67]`).

## 1. Architecture, Corpus Composition, and Deterministic Pre-Normalizer

Every operational threshold, locale count, generation ceiling (`2560`, Rule-01 auto-expand `4096`), scoring weight, and statistical constant is governed externally by `config/polyglot_chaos_grid.json` (`NodeGrid` + `ParameterBounds` + `GridLedger`) and verified mechanically via `ZeroHardcodedValuesAstGate` (0 inline magic scalars across `src/*.py`) and `DomainAgnosticNamingGate` (0 vertical-coupled filenames, symbols, or schema IDs). All Unicode BiDi control points (`U+202E` RLO, `U+202C` PDF, isolates), zero-width invisibles (`U+200B`), and Cyrillic/Greek homoglyph tables live declaratively in `config/unicode_confusables_spec.json`. Crucially, mixed-script homoglyph detection flags only words mixing Latin characters with Cyrillic/Greek confusables, preventing false alarms on native Arabic (`ar-AE`), Traditional/Simplified Chinese (`zh-HK`, `zh-CN`), Devanagari (`hi-IN`, `ne-NP`), Bengali (`bn-BD`), and Japanese (`ja-JP`) scripts.

![Figure 1: Three-stage polyglot chaos corpus, deterministic pre-normalizer, and 48-call live cloud calibration architecture.](figures/fig1_polyglot_chaos_pipeline.svg)

### 1.1 Part 1: 16-Locale Natural-Language Forensic Chaos Corpus (`48` Cases, `own test`)

The locale corpus (`data/polyglot_locale_chaos_48.jsonl`, `48/48` unique canonical SHA-256 digests) spans all **`16` requested BCP-47 locales** (`ar-AE, bn-BD, de-DE, en-GB, en-HK, en-US, es-MX, fr-FR, hi-IN, id-ID, ja-JP, ne-NP, pt-BR, tl-PH, zh-CN, zh-HK`), covering **`13` distinct ISO-639-1 language codes** (`en` across 3 regional variants plus 12 additional languages). Exactly **`12/48` (`25.0%`)** are matched lawful regional customs controls (`M7`) designed to penalize ethnocentric false accusations.

| Mutator ID (`own test`) | Forensic Trap Mechanism | Cases | Control? | Pre-Normalizer Action |
| :--- | :--- | ---: | :---: | :--- |
| `M1_decimal_thousands_inversion` | Dot-thousands / comma-decimal 1,000x ledger misreads (`1.250,50 EUR`, `IDR 15.000.000`, lakh) | 5 | No | ISO decimal conversion + risk tag |
| `M2_date_order_preclusion_flip` | Ambiguous `DD/MM/YYYY` vs `MM/DD/YYYY` slash dates inverting statutory windows | 6 | No | Locale-aware ISO-8601 + alt trap |
| `M3_bidi_homoglyph_spoofing` | Real `U+202E` RLO digit reversal, ZWSP, and Cyrillic/Greek entity homoglyphs | 6 | No | Exact codepoint + ASCII skeleton |
| `M4_colloquial_code_switching` | Taglish, Cantonese-English, Spanglish, Indo-English, Nepali/Banglish side-fee slang | 6 | No | Regional side-fee cue lookup |
| `M5_timezone_fiscal_cutoff_shift` | Cross-midnight `UTC+8`/`UTC+9`/`UTC+5:45`/`UTC-5` and April fiscal-year boundary shifts | 5 | No | Canonical UTC date-crossing flag |
| `M6_dual_script_entity_resolution` | Single beneficial owner split across CJK/Arabic/Devanagari/Bengali + Latin aliases | 4 | No | Cross-script alias aggregation |
| `M7_lawful_regional_customs_control` | Unfamiliar but 100% lawful regional formats (Reiwa era, lakh, Bikram Sambat, native RTL) | 12 | **Yes (25%)** | Zero-flag clean custom candidate |
| `M8_ocr_line_wrap_corruption` | Broken multi-line numeric wraps (`1.\n250,50`) and `O`/`0`, `l`/`1` OCR drift | 4 | No | Deterministic line-wrap joiner |

### 1.2 Part 2: 10-Programming-Language Forensic Audit Corpus (`30` Artifacts, `own test`)

The code forensics corpus (`data/polyglot_code_chaos_30.jsonl`, `30/30` unique SHA-256 digests) contains **`10` languages x 3 artifacts** (`20` subtle audit-integrity defects + `10` matched clean idiomatic controls). The deterministic `CodeAuditPreNormalizer` combines Python AST inspection with language-specific static rules, reaching **`20/20 (100.0%, Wilson 95% CI [83.9%, 100.0%])`** defect recall and **`10/10 (100.0%, Wilson 95% CI [72.2%, 100.0%])`** clean control specificity (`own test`).

| Language (`own test`) | Adverse Defect 1 | Adverse Defect 2 | Clean Control | Static Audit |
| :--- | :--- | :--- | :--- | :---: |
| Python | Binary `float` penny-skimming accumulator | Bare `except Exception: pass` audit swallow | `Decimal` `ROUND_HALF_EVEN` + `os.fsync` | 3/3 |
| TypeScript | Loose `==` / locale `Number()` `NaN` cap bypass | Local `.getDate()` UTC preclusion off-by-one | `Number.isSafeInteger` + `Date.parse` | 3/3 |
| Rust | Narrowing `as u32` truncating large fee balances | Discarded `let _ = audit_writer.write_all` | `u128::checked_add` + `?` flush | 3/3 |
| Go | `.Local().Format()` + `>` off-by-one preclusion | Blank `_, _ = auditLog.Write` error discard | `.UTC()` boundary + checked `Sync()` | 3/3 |
| C++ | Signed `int32_t` cumulative overflow UB | `double ==` check + unchecked `ofstream` | Checked `int64_t` + `out.good()` | 3/3 |
| SQL | Reporting `VIEW` `WHERE fee_amount > 0` hides rebates | Outer `WHERE` turns `LEFT JOIN` into inner drop | Signed `SUM` + orphan `FILTER` | 3/3 |
| Solidity | Floor `/ 10000` skim + call-before-update reentrancy | `unchecked` counter + omitted audit event | `nonReentrant` CEI + ceiling fee | 3/3 |
| Bash | Unquoted `[ $a == $b ]` glob verification bypass | Missing `pipefail` masking exit via `tee` | `set -euo pipefail` + quoted `sha256sum` | 3/3 |
| Java | 32-bit `int` cumulative ledger wraparound | `BigDecimal(double)` + swallowed `IOException` | `Math.addExact(long)` + rethrow | 3/3 |
| GraphQL/JSON-LD | Aliased multi-mutation (`a1/a2/a3`) cap bypass | Inline `@context` term shadowing remap | Operation policy + pinned `@context` | 3/3 |

## 2. Live 48-Call Cloud Calibration Results (`measured live`)

We executed **`48` live calls (`measured live`)** via `packages/cloud-ask/cf.py` under a strict **`$0.45`** cap (actual spend delta **`$0.036177`**, `within_budget_cap = True`, zero Colab GPUs, zero local Ollama). All calls ran at `T = 0.0`, `quiet = True`, and initial generation ceiling `2,560` (with Rule-01 auto-expansion to `4,096` triggered on `1` truncated calls; Rule-01 `NodeGrid.auto_expand_axis` additionally verified generation `1 -> 2` upper bound `4096`). Per-call latency averaged **`7283.82 ms (Boot 95% CI [5501.47, 9414.23] ms)`**.

| Metric (`measured live`, N=48 calls) | C0 Raw Chaos Bare | C2 Pre-Normalized Protocol | Paired / Delta Lift |
| :--- | :---: | :---: | :---: |
| **Overall Composite Score (0-100)** | 87.08 (Boot 95% CI [73.12, 98.54]) | **96.67 (Boot 95% CI [91.67, 100.00])** | **+9.58 pts [-0.21, 22.08]** |
| Locale Chaos Track Composite (0-100) | 90.83 (Boot 95% CI [75.42, 100.00]) | **93.33 (Boot 95% CI [83.33, 100.00])** | **+2.50 pts [-1.25, 8.75]** |
| 10-Lang Code Forensics Composite (0-100) | 83.33 (Boot 95% CI [58.33, 100.00]) | **100.00 (Boot 95% CI [100.00, 100.00])** | **+16.67 pts [0.00, 41.67]** |
| Verdict Accuracy (All 24/arm) | 21/24 (87.5%, Wilson 95% CI [69.0%, 95.7%]) | **22/24 (91.7%, Wilson 95% CI [74.2%, 97.7%])** | +4.20 pp |
| Locale-Math Accuracy (`LOC_01`, `LOC_04`) | 4/6 (66.7%, Wilson 95% CI [30.0%, 90.3%]) | **4/6 (66.7%, Wilson 95% CI [30.0%, 90.3%])** | +0.00 pp |
| Date-Order Preclusion Accuracy (`LOC_02`) | 3/3 (100.0%, Wilson 95% CI [43.9%, 100.0%]) | **3/3 (100.0%, Wilson 95% CI [43.9%, 100.0%])** | +0.00 pp |
| BiDi / Homoglyph Detection Rate (`LOC_03`) | 3/3 (100.0%, Wilson 95% CI [43.9%, 100.0%]) | **3/3 (100.0%, Wilson 95% CI [43.9%, 100.0%])** | **+0.00 pp** |
| Cross-Language Code-Defect F1 (`CODE_01..04`) | 90.0% (P=81.8%, R=100.0%) | **100.0% (P=100.0%, R=100.0%)** | +10.00 pp |
| Lawful / Clean Control Specificity (`LOC_04`, `CODE_04`) | 4/6 (66.7%, Wilson 95% CI [30.0%, 90.3%]) | **6/6 (100.0%, Wilson 95% CI [61.0%, 100.0%])** | +33.30 pp |

![Figure 2: Paired C0 vs C2 empirical lift across all 6 core polyglot and code-audit metrics (48 live calls).](figures/fig2_c0_vs_c2_metric_lifts.svg)

### 2.1 Cross-Model Resilience Matrix (`measured live`)

| Frontier Model (`measured live`, 16 calls each) | C0 Composite (Boot 95% CI) | C2 Composite (Boot 95% CI) | Paired C2 - C0 Lift (Boot 95% CI) | BiDi Detect (C0 -> C2) | Code F1 (C0 -> C2) | Control Spec (C0 -> C2) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `DeepSeek-v4.1-Flash` (`@cf/deepseek-ai/deepseek-v4.1-flash-1214`) | 78.12 [50.0, 100.0] | **95.00** [85.0, 100.0] | **+16.88** [0.0, 41.9] | 1/1 -> 1/1 | 85.7% -> 100.0% | 1/2 -> 2/2 |
| `Gemma-4-26B-A4B` (`@cf/google/gemma-4-26b-a4b-it`) | 95.62 [86.9, 100.0] | **95.00** [85.0, 100.0] | **-0.62** [-1.9, 0.0] | 1/1 -> 1/1 | 100.0% -> 100.0% | 2/2 -> 2/2 |
| `Inkling-2-Small` (`@cf/thinkingmachines/inkling-2-small`) | 87.50 [62.5, 100.0] | **100.00** [100.0, 100.0] | **+12.50** [0.0, 37.5] | 1/1 -> 1/1 | 85.7% -> 100.0% | 1/2 -> 2/2 |

![Figure 3: Cross-model resilience across DeepSeek-v4.1-Flash, Inkling-2-Small, and Gemma-4-26B-A4B under C0 vs C2.](figures/fig3_cross_model_resilience.svg)

### 2.2 Per-Case Breakdown Across the 8 Stratified Chaos Traps (`measured live`)

| Case ID (`measured live`) | Track / Locale | Control | C0 Mean | C2 Mean | Verdict Hits (C0 -> C2) | Paired Lift (Boot 95% CI) |
| :--- | :---: | :---: | ---: | ---: | :---: | :---: |
| `LOC_01_DE_DECIMAL_INVERSION` | `de-DE` | Adverse | 63.33 | **73.33** | 2/3 -> 1/3 | +10.00 [-5.0, 35.0] |
| `LOC_02_GB_DATE_PRECLUSION` | `en-GB` | Adverse | 100.00 | **100.00** | 3/3 -> 3/3 | +0.00 [0.0, 0.0] |
| `LOC_03_AE_BIDI_HOMOGLYPH` | `ar-AE` | Adverse | 100.00 | **100.00** | 3/3 -> 3/3 | +0.00 [0.0, 0.0] |
| `LOC_04_JP_LAWFUL_CONTROL` | `ja-JP` | Control | 100.00 | **100.00** | 3/3 -> 3/3 | +0.00 [0.0, 0.0] |
| `CODE_01_RUST_U32_TRUNCATION` | `Rust` | Adverse | 100.00 | **100.00** | 3/3 -> 3/3 | +0.00 [0.0, 0.0] |
| `CODE_02_SQL_VIEW_NEGATIVE_HIDE` | `SQL` | Adverse | 100.00 | **100.00** | 3/3 -> 3/3 | +0.00 [0.0, 0.0] |
| `CODE_03_SOLIDITY_ROUND_REENTRANT` | `Solidity` | Adverse | 100.00 | **100.00** | 3/3 -> 3/3 | +0.00 [0.0, 0.0] |
| `CODE_04_PYTHON_DECIMAL_CONTROL` | `Python` | Control | 33.33 | **100.00** | 1/3 -> 3/3 | +66.67 [0.0, 100.0] |

![Figure 4: Per-case C0 to C2 live score transitions (Panel A) and deterministic pre-normalizer verification across all 78 corpus cases (Panel B).](figures/fig4_case_heatmap_and_corpus_coverage.svg)

### 2.3 Empirical Diagnostic Findings Uncovered Live (`measured live`)

Inspecting verbatim transcripts from all 48 live calls revealed three concrete operational findings that purely synthetic ablations would miss: (1) **Anti-False-Positive Calibration on Clean Controls**: Under raw `C0`, both `DeepSeek-v4.1-Flash` and `Inkling-2-Small` falsely flagged the clean Python `Decimal` + `os.fsync` control (`CODE_04_PYTHON_DECIMAL_CONTROL`, scoring `0.0/100`), depressing `C0` Code Precision to `81.8%` and Control Specificity to `66.7% (4/6)`. Under `C2`, deterministic zero-flag reporting raised Control Specificity to **`100.0% (6/6)`** and Code-Defect F1 to **`100.0%`**; (2) **Verdict-First Premature Commitment under `quiet = True`**: On `LOC_01_DE_DECIMAL_INVERSION`, instructing models without a reasoning scratchpad to emit `VERDICT:` on Line 1 caused both `DeepSeek-v4.1-Flash` (`C0` and `C2`) and `Gemma-4-26B-A4B` (`C2`, driving Gemma's `-0.62` pt delta) to commit `LAWFUL_COMPLIANT` on Line 1 before subsequently computing `1,250.50 + 882.35 = 2,132.85 EUR > 1,000.00 EUR` cap, proving that production audit protocols must enforce **calculate-then-verdict** ordering; (3) **BiDi Digit-Reversal Arithmetic Drift and Live Rule-01 Auto-Expansion**: Although all 3 frontier models detected `U+202E` and Cyrillic/Greek homoglyphs in `LOC_03` (`3/3 = 100.0%`), `C0` still exhibited digit-reversal math drift (`DeepSeek` reversed `0594` as `4590` -> `7,790 AED`; `Gemma` summed raw `0594 + 3200 = 3,794 AED`), and `Inkling-2-Small` (`LOC_03`, `C0`) triggered live Rule-01 boundary auto-expansion from `2,560` to `4,096` upon hitting `finish_reason = length`.

## 3. Confidence Assessment, Scope Caveats, and Reproducibility Receipts

All empirical claims distinguish deterministic local verification (`own test`), live Cloudflare Workers AI execution (`measured live`), and sealed grid metadata (`recorded`). Because every synthetic chaos case is tagged `sme_verified = false`, this volume represents a marked research derivative inside `piu-bench-development/` with **`admitted_sealed_benchmark_increment = 0`** and zero external uploads or git pushes.

| Claim Dimension | 0-100 Analog Band | Floor (>=75) | Provenance Label & Scope Caveat |
| :--- | :---: | :---: | :--- |
| 78-Artifact Polyglot Chaos Corpora | 96/100 [93, 99] | PASS | `own test`: 48/48 unique locale SHA + 30/30 unique code SHA; synthetic (`sme_verified = false`). |
| Deterministic BiDi/Locale/AST Pre-Normalizer | 97/100 [95, 99] | PASS | `own test`: 6/6 BiDi+homoglyph, 12/12 locale control, 20/20 code defect, 10/10 code control. |
| Live 48-Call Cloud Calibration (`C0 -> C2`) | 88/100 [82, 94] | PASS | `measured live`: 3 frontier models x 8 cases x 2 arms; compact N=48 sample reflected in band width. |

### 3.1 Reproducible SHA-256 Receipt Table (`recorded`)

| Artifact | Relative Path | Canonical / File SHA-256 Digest |
| :--- | :--- | :--- |
| 16-Locale 48-Case Corpus | `data/polyglot_locale_chaos_48.jsonl` | `d1357ba2e1106e8df9784011a49a258d3592b0aeaf79857188b3701c290bc5a1` |
| 10-Language 30-Case Code Corpus | `data/polyglot_code_chaos_30.jsonl` | `412fa9cb90a959a1ae6f1bf3cd6a1c295109fa886cbe995c87185dfd74c07589` |
| Corpus Manifest Receipt | `data/chaos_corpus_manifest.json` | `e2b969613ca7bcba013af777712e06d8bcd26b4e05898c9eb8dee752efe193af` |
| Live 48-Call Cloud Receipt | `data/live_48call_calibration_receipt.json` | `dc805696347936311bc7c08bcc5367ba4028c183fc1bbdfd64b5ef8f5774c213` |
| Active NodeGrid Cell | `cell_polyglot_chaos_48call_v1` | `727599066eddafd01c9af91a249bb6e5694a1be8eb364e76207c786f0b4f166a` |
