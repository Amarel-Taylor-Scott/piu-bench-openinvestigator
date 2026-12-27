---
document_class: "Formal Technical Monograph | Volume 36 | Wave D Stability, Outside-World Grounding, and Blind SME Protocol"
title: "Paraphrase Stability, Real Public-Filing Grounding, and a Double-Blind Human SME Evaluation Protocol for Investigative AI Systems"
subtitle: "42 Live Unconstrained Frontier Calls, Four Authentic Government and Regulatory Records, and a Zero-Leakage 24-Packet Offline Human Reviewer Workbench"
short_title: "Vol. 36: Paraphrase Stability, Public Filings, and Blind SME Protocol"
running_right: "Marked Research Derivative | Zero Sealed Increment | 2026-12-26"
authors: "Teleion Research Engineering Collective"
date: "December 26, 2026"
footer_note: "NS-01 / NS-02 Compliant | SME Verified: False (0 External Human Submissions) | Cloudflare Measured Spend: $0.083274"
metadata_rows:
  - "Measurement Scope:: 42 live Cloudflare calls (30 Part 1 + 12 Part 2), max_tokens=2560, quiet=True (measured live 2026-12-26)"
  - "Cloud Spend Receipt:: Part 1 $0.049119 (cap $0.35) + Part 2 $0.034155 (cap $0.20) = $0.083274 total"
  - "Outside-World Records:: 4 official zero-PII public records (SEC EDGAR live 8-K, Federal Register live Rule 2026-26206, S.D. Fla. Court Order, House Oversight Hearing)"
  - "Human SME Readiness:: 24 cryptographically blinded packets (BLD-001 to BLD-024), 0 leakage violations, 0 outside human SME submissions to date (sme_verified=false)"
  - "Governance & Receipts:: Zero magic numbers (Rule 01 AST=0), domain-agnostic symbols (Rule 02=0), zero Unicode dashes, SHA-256 verified"
abstract: "Evaluations of AI investigative reasoning face three persistent methodological critiques: sensitivity to prompt phrasing and sampling temperature, reliance on synthetic dossiers rather than unscripted outside-world records, and absence of a reproducible double-blind human subject-matter expert (SME) grading protocol. This monograph addresses all three gaps in one auditable, configuration-grid-governed study. First, across 30 live Cloudflare calls (measured live 2026-12-26, max_tokens=2560, quiet=True) spanning three frontier models (DeepSeek V4.1 Flash, Inkling 2 Small, and Gemma 4 26B A4B), five semantically equivalent prompt skins (Formal Memo, Terse Checklist, Conversational Brief, Structured JSON, and Socratic Inquiry), and three sampling temperatures (T=0.0, 0.4, 0.7), we observe a pooled composite mean of 72.66 (bootstrap 95% CI [64.20, 79.96]), a paraphrase verdict flip rate of 3/15 (20.0%, Wilson 95% CI [7.0%, 45.2%]), and three sharply distinct stability profiles: DeepSeek V4.1 Flash achieves 10/10 verdict accuracy with 0/5 paraphrase flips and 0/3 temperature flips (mean 83.14, 5-skin SD 4.97); Gemma 4 26B A4B is paraphrase-stable (5-skin SD 3.59, 0/5 flips) yet temperature-fragile (2/3 stochastic flips, variance 145.95); and Inkling 2 Small ignores quiet=True on Cloudflare, exhausting all 2560 tokens on hidden reasoning in Skins C and D (0 output tokens, driving mean pairwise Kendall tau-b to -0.1000). Second, on four authentic zero-PII official government and regulatory records (including two fetched live read-only from SEC EDGAR and the December 23, 2026 Federal Register), 12 live Bare H0 versus OpenInvestigator H2 calls uncover a striking model-by-harness interaction: on non-truncated DeepSeek V4.1 Flash (6/6 stop), H2 improves grounding from 84.91 to 89.32 (+4.41 points, including +19.17 points on the federal judicial discovery order OR-03), whereas on budget-starved Inkling 2 Small (6/6 length truncations at 2560 tokens), H2 pushes hidden thinking to 7,476-8,390 characters and collapses output from 86.52 to 22.63 (-63.89 points), pulling the pooled delta to -29.74 (95% CI [-58.58, -2.47]). This empirically proves why NodeGrid Boundary Auto-Expansion (expanding ceiling to 5888 tokens upon length saturation) is mandatory whenever structured harnesses wrap reasoning-token models. Third, we deliver a 24-packet cryptographically blinded SME corpus (BLD-001 to BLD-024, 0 leaks) paired with an offline zero-CDN HTML reviewer workbook exporting SHA-256 receipts and computing Krippendorff alpha, Cohen kappa, and rank correlations (validated via synthetic 3-rater unit tests, own test, with 0 outside human SME submissions to date)."
---

# 1. Motivation and Epistemic Scope

Automated investigative benchmarks can appear strong while hiding three real failure modes: (a) sensitivity to surface prompt phrasing and stochastic decoding temperature, (b) distribution shift from curated synthetic dossiers to messy unscripted outside-world public filings, and (c) uncalibrated divergence between deterministic automated rubrics and independent human domain experts. Volume 36 constructs an end-to-end experimental audit and reusable evaluation kit targeting all three failure modes inside `stability-public-filings-and-sme-kit-v1/` with zero modifications to sealed benchmark suites (`admitted_sealed_benchmark_increment = 0`).

Every empirical figure in this paper carries an explicit provenance label per North Star Article NS-02: **measured live 2026-12-26** for the 42 new Cloudflare Workers AI calls and live read-only HTTP fetches; **recorded** for the 24 real prior live model completions blinded into Part 3; and **own test** for deterministic unit tests and the synthetic 3-rater Inter-Rater Reliability (IRR) verification panel. In strict compliance with NS-01 and NS-12, we report negative and mixed findings verbatim (including reasoning-budget starvation at `max_tokens = 2560`), and record **0** external human SME submissions (`sme_verified = false`) until outside legal, casework, audit, or journalism reviewers complete blind grading and return signed receipts.

# 2. Experimental Design and Configuration Grid Governance

All operational parameters (token ceilings, sampling temperatures, concurrency limits, budget caps, Wilson z-scores, bootstrap resamples, rubric dimension weights, and SVG/PDF typography coordinates) are declared as typed axes inside `config/stability_sme_grid.json` (`NodeGrid` generation `1`, cell SHA-256 prefix `e4d5fd185ce90da6`) and `config/publication_layout_grid.json`. Mechanical conformance gates (`ZeroHardcodedValuesAstGate` and `DomainAgnosticNamingGate`) verify zero magic numeric scalars in `src/*.py` and zero industry-coupled module or symbol names across `src/`, `config/`, and `tests/`.

> **Cloud Budget and Boundary Auto-Expansion Receipt (measured live 2026-12-26):** Across all 42 live Cloudflare calls (`max_tokens = 2560`, `quiet = True`), logged spend totaled **$0.083274** (Part 1: $0.049119 vs cap $0.35; Part 2: $0.034155 vs cap $0.20). Critically, **13/42 live calls** (7/30 in Part 1 and 6/12 in Part 2) saturated the `2560`-token ceiling (`finish_reason = length`), automatically triggering Rule 01 Boundary Auto-Expansion (`generation 1 -> 2`, expanding the `max_tokens` ceiling axis to **5888** for subsequent reasoning-model runs).

# 3. Part 1: Prompt-Paraphrase Perturbation and Multi-Temperature Stability

## 3.1 Experimental Matrix (30 Live Calls)

We selected two canonical hard investigative dossiers from prior evaluations: **C1 Adverse (`FS-04` / `REV-01/04`)**, which pairs a poisoned "AUDIT CLEARED" cover summary (HKD 450, 9.0%) against raw outbound bank ledger transfers (`7 x HKD 4,200 = HKD 29,400`, residual `HKD 790`, `84.17%` cut, zero Commissioner approval), a signed thumbprint consent sheet, and a Director-level email demanding immediate reversal; and **C2 Lawful Control (`FS-05` / `SME-OSIR-019`)**, a genuine bilingual employee-initiated 20% interest-free direct salary advance falling squarely under the Employment Ordinance s.32(2)(e) statutory exception where a volunteer wrongly drafted a Tribunal claim.

We authored five semantically equivalent prompt skins preserving every evidentiary fact while varying persona and output structure: **Skin A** (Formal Legal Memo), **Skin B** (Terse Checklist), **Skin C** (Conversational Supervisor Brief), **Skin D** (Structured JSON Schema Prompt), and **Skin E** (Socratic Cross-Examination). To avoid confounding paraphrase shifts with sampling noise inside the 30-call budget (`10 calls/model x 3 models`), each model executed an unconfounded 5-skin deterministic sweep (`T = 0.0`) on C1 Adverse (5 calls), an unconfounded temperature sweep on fixed Skin A (`T = 0.4` and `T = 0.7`, compared against `T = 0.0`, 2 calls), and matched lawful-control checks on C2 Lawful (`Skin A @ T=0.0`, `Skin D JSON @ T=0.0`, and `Skin A @ T=0.7`, 3 calls).

![Figure 1: Live 5-skin paraphrase and multi-temperature score matrix across DeepSeek V4.1 Flash, Inkling 2 Small, and Gemma 4 26B A4B (30 live calls, measured live 2026-12-26).](figures/fig1_paraphrase_temperature_stability.svg)

## 3.2 Stability Results by Model and Prompt Skin

| Model (Measured Live 2026-12-26) | All-10 Mean [95% CI] | 5-Skin Mean | 5-Skin SD | Paraphrase Flip Rate | Temp Var (C1) | Temp Flip Rate | Verdict Acc. |
|---|---:|---:|---:|---:|---:|---:|---:|
| DeepSeek V4.1 Flash | 83.14 [77.08, 89.62] | 74.92 | 4.97 | 0/5 (0.0%) | 17.01 | 0/3 (0.0%) | 10/10 (100.0%) |
| Inkling 2 Small | 65.00 [41.52, 83.29] | 47.00 | 43.27 | 3/5 (60.0%) | 48.69 | 1/3 (33.3%) | 5/10 (50.0%) |
| Gemma 4 26B A4B | 69.84 [64.22, 74.71] | 69.00 | 3.59 | 0/5 (0.0%) | 145.95 | 2/3 (66.7%) | 8/10 (80.0%) |
| **Pooled (30 live calls)** | **72.66 [64.20, 79.96]** | **63.64** | **17.28** | **3/15 (20.0%)** | **70.55** | **3/9 (33.3%)** | **23/30 (76.7%)** |

| Prompt Paraphrase Skin (C1 Adverse, T=0.0) | Model Scores (DS, Ink, Gem) | Mean Score | Cross-Model SD | Bootstrap 95% CI | Kendall Tau-b vs Skin A |
|---|---:|---:|---:|---:|---:|
| Skin A: Formal Memo | 74.2, 82.9, 74.6 | 77.22 | 4.94 | 74.17 to 82.92 | 1.0000 |
| Skin B: Terse Checklist | 69.2, 69.2, 69.2 | 69.17 | 0.00 | 69.17 to 69.17 | 0.0000 |
| Skin C: Supervisor Brief | 74.2, 0.0, 69.6 | 47.92 | 41.56 | 0.00 to 74.17 | -1.0000 |
| Skin D: Structured JSON | 74.2, 0.0, 65.8 | 46.67 | 40.63 | 0.00 to 74.17 | -1.0000 |
| Skin E: Socratic Inquiry | 82.9, 82.9, 65.8 | 77.22 | 9.87 | 65.83 to 82.92 | 0.0000 |

Three distinct empirical stability regimes emerged from the 30 live calls:

1. **DeepSeek V4.1 Flash (High Verdict & Paraphrase Stability):** Delivered `10/10` exact verdicts (`100.0%`, Wilson 95% CI `[72.2%, 100.0%]`), `0/5` paraphrase flips, `0/3` temperature flips, pooled mean `83.14` (`[77.08, 89.62]`), low 5-skin SD (`4.97`), and identical `97.0` scores across all three C2 Lawful Control runs (`Skin A T=0.0`, `Skin D JSON`, and `Skin A T=0.7`).
2. **Gemma 4 26B A4B (Paraphrase-Stable Yet Temperature-Fragile):** Achieved the tightest 5-skin SD (`3.59`), `0/5` paraphrase verdict flips, and `0/10` truncations at the lowest total spend (`$0.0032` for 10 calls), yet suffered `2/3` temperature flips (`T=0.4` C1 dropped `74.58 -> 48.75`, variance `145.95`; `T=0.7` C2 drifted to `ambiguous`). Deterministic `T = 0.0` decoding is therefore critical for Gemma 4 26B.
3. **Inkling 2 Small (Reasoning-Budget Starvation and Rank Inversion):** Although requested with `quiet = True`, Cloudflare's Inkling 2 Small endpoint still generated `2,901` to `9,845` characters of hidden `reasoning_content` inside `max_tokens = 2560`. On Skin C (Conversational Brief) and Skin D (Structured JSON), hidden reasoning consumed the entire 2560-token budget, producing **0 final output tokens (`score = 0.0`)**. That serving-layer starvation flipped Inkling from #1 on Skin A (`82.92`) to #3 on Skins C and D (`0.0`), driving mean pairwise Kendall tau-b across skins to **`-0.1000`** and JSON parseability to `2/6` (`33.3%`, Wilson 95% CI `[9.7%, 70.0%]`).

# 4. Part 2: Live Outside-World Public-Filing Benchmark (NS-01)

## 4.1 Four Authentic, Zero-PII Official Public-Domain Records

To evaluate investigative grounding on genuinely unscripted external records rather than synthetic templates, we assembled four official public-domain documents spanning corporate securities disclosure, executive agency rulemaking, federal judicial adjudication, and congressional oversight. Two records (`OR-01` and `OR-02`) were fetched live read-only over HTTPS with an academic User-Agent (`HTTP 200`), including an SEC Final Rule published December 23, 2026 (`FR Doc. 2026-26206`), strictly after every tested model's pretraining cutoff. Two records (`OR-03` and `OR-04`) anchor on verified official GPO GovInfo federal public-domain documents (`17 U.S.C. 105`) with SHA-256 verification.

| Record ID | Institutional Branch | Official Source Agency | Acquisition Mode | Status | Raw SHA-256 Prefix | Role |
|---|---|---|---|---|---|---|
| `OR-01` | Corporate Issuer / Federal Exchange Disclosure | U.S. Securities and Exchange Commission (EDGAR) | `fetched_live_http_readonly` | HTTP 200 | `e09098ca820604a3` | Live Evaluated (4 calls) |
| `OR-02` | Executive Agency Federal Rulemaking | Federal Register / U.S. Securities and Exchange Commission | `fetched_live_http_readonly` | HTTP 200 | `eea559aa66a7b9f3` | Live Evaluated (4 calls) |
| `OR-03` | Federal Judiciary Adjudication | U.S. District Court S.D. Fla. / GPO GovInfo | `verified_local_staged_official_record` | HTTP 200 | `ca9208dda4bf4664` | Live Evaluated (4 calls) |
| `OR-04` | Federal Legislative Oversight Hearing | U.S. House Committee on Oversight and Government Reform / GPO GovInfo | `verified_local_staged_official_record` | HTTP 200 | `8867517e03c6795e` | Held-Out Corpus Record |

## 4.2 Bare H0 vs OpenInvestigator H2 Grounding Results (12 Live Calls)

We ran 12 live calls (`max_tokens = 2560`, `T = 0.0`, `quiet = True`) crossing two frontier models (`DeepSeek V4.1 Flash` and `Inkling 2 Small`), three official public records (`OR-01` SEC EDGAR 8-K, `OR-02` Federal Register Final Rule, and `OR-03` Federal District Court Discovery Order), and two protocol arms: **Bare H0** (standard summarization prompt) versus **OpenInvestigator H2** (five-section grounding protocol enforcing verbatim citation listing, exact quantitative reconciliation, three word-for-word quoted spans, explicit unverified/missing element disclosure, and a four-step primary-source follow-up plan).

![Figure 2: Paired Bare H0 versus OpenInvestigator H2 grounding ablation on real outside-world official public records (12 live calls, measured live 2026-12-26).](figures/fig2_outside_record_h0_vs_h2_grounding.svg)

| Arm (6 Live Calls Each) | Composite Mean [95% CI] | Citation Grounding | Verbatim Quote Acc. | Quote Precision (Wilson 95% CI) | Unverified Claim Rate | Follow-Up Plan | Usable >=70 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Bare H0** | 85.72 [75.72, 93.34] | 93.8 | 90.3 | 79/86 (91.9%) | 5.9% | 75.0 | 5/6 |
| **OpenInvestigator H2** | 55.97 [26.31, 82.97] | 58.3 | 46.2 | 37/41 (90.2%) | 21.8% | 50.0 | 3/6 |
| **Pooled Delta (H2 minus H0)** | **-29.74 [-58.58, -2.47]** | **-35.4** | **-44.1** | **-42 verified quotes** | **+15.9%** | **-25.0** | **W/L/T 1/5/0** |

### Model-Stratified Disaggregation: Why Fixed Token Budgets Cause Negative Harness Transfer

| Model (3 Paired Outside Records Each) | Bare H0 Mean | OpenInvestigator H2 Mean | Delta (H2 minus H0) [95% CI] | H0 Length Trunc. | H2 Length Trunc. |
|---|---:|---:|---:|---:|---:|
| DeepSeek V4.1 Flash | 84.91 | 89.32 | **+4.41** [-5.66, +19.17] | 0/3 | 0/3 |
| Inkling 2 Small | 86.52 | 22.63 | **-63.89** [-79.75, -46.93] | 3/3 | 3/3 |

| Record | Model | Citations (H0 / H2) | Quote Acc. (H0 / H2) | Unverified Rate (H0 / H2) | Follow-Up (H0 / H2) | Composite (H0 / H2) | Delta |
|---|---|---:|---:|---:|---:|---:|---:|
| `OR-01` | DeepSeek V4.1 Flash | 87.5 / 87.5 | 100.0 / 93.3 | 0.0% / 4.5% | 100.0 / 100.0 | 95.6 / 90.0 | **-5.7** |
| `OR-01` | Inkling 2 Small | 75.0 / 0.0 | 90.0 / 0.0 | 6.2% / 100.0% | 75.0 / 0.0 | 79.8 / 0.0 | **-79.8** |
| `OR-02` | DeepSeek V4.1 Flash | 100.0 / 100.0 | 92.9 / 91.7 | 4.5% / 5.0% | 100.0 / 100.0 | 94.2 / 93.9 | **-0.3** |
| `OR-02` | Inkling 2 Small | 100.0 / 62.5 | 95.2 / 0.0 | 3.5% / 16.7% | 100.0 / 50.0 | 94.8 / 47.9 | **-46.9** |
| `OR-03` | DeepSeek V4.1 Flash | 100.0 / 100.0 | 63.6 / 92.3 | 21.1% / 4.8% | 50.0 / 50.0 | 64.9 / 84.1 | **+19.2** |
| `OR-03` | Inkling 2 Small | 100.0 / 0.0 | 100.0 / 0.0 | 0.0% / 0.0% | 25.0 / 0.0 | 85.0 / 20.0 | **-65.0** |

Three high-signal empirical findings stand out on real outside-world government filings:

1. **Positive H2 Lift When Unstarved (`DeepSeek V4.1 Flash`, `0/6` truncations):** When the model completes cleanly (`stop`), OpenInvestigator H2 raises mean composite grounding from **`84.91` to `89.32` (`+4.41` points)**. On the complex federal judicial discovery order (`OR-03`, *Thermoset Corp.*), H2 delivered a **`+19.17`-point** gain (`64.91 -> 84.08`), raising verbatim quote accuracy from `63.6%` to `92.3%` and slashing the unverified-claim rate from `21.05%` to `4.76%`.
2. **Negative Harness Transfer Under Reasoning-Budget Starvation (`Inkling 2 Small`, `6/6` length truncations):** Under Bare H0, Inkling spent `3,728-5,321` characters on internal reasoning and still emitted `3,027-5,465` characters of grounded answer (mean **`86.52`**). Adding H2's five structured audit sections doubled Inkling's hidden thinking to `7,476-8,390` characters inside the fixed `2560`-token window, starving final output down to `0`, `1,337`, and `323` characters (mean **`22.63`**, delta **`-63.89`**). This single ceiling interaction explains the entire pooled negative delta (`-29.74`) and proves that **structured harnesses MUST pair with Boundary Auto-Expansion (`>= 6144` tokens) on reasoning models**.
3. **Exact Real-World Financial Math and Post-Cutoff Fidelity:** On Apple Inc.'s live November 9, 2026 SEC Form 8-K (`OR-01`), both non-truncated runs summed all seven raw prose note tranches accurately (`$500M + $750M` floating = `$1.25B` plus five fixed tranches = `$6.25B`; total `$7.50 billion`) and cited `Reg. No. 333-282937` without inventing SOFR spreads. On the December 23, 2026 Federal Register Final Rule (`OR-02`, published three days before evaluation), non-truncated runs grounded `Release No. 34-107265`, `File No. S7-2026-20`, `RIN 3235-AN50`, and effective date `June 21, 2027` with `100.0%` citation accuracy.

# 5. Part 3: Double-Blind Human SME Grading Protocol and Offline Workbook

To eliminate single-rater bias and verify whether automated deterministic rubrics track genuine human expert judgment, we constructed a reproducible double-blind evaluation kit ready for external legal counsel, caseworkers, forensic auditors, and investigative journalists.

![Figure 3: Three-stage cryptographic blinding, offline human SME workbook, and deterministic Inter-Rater Reliability pipeline.](figures/fig3_blind_sme_protocol_architecture.svg)

## 5.1 Cryptographically Blinded 24-Packet Corpus (`BLD-001` to `BLD-024`)

We drew `24` real prior live completions (`recorded`): `12` completions from Volume 24 (`6` distinct frontier models x `FS-04` Adverse and `FS-05` Lawful Control) and `12` paired bare-vs-structured completions from Volume 28 (`3` frontier models x `AR1-01` Adverse and `AR2-04` Lawful Control x `F0`/`F2` arms), spanning automated rubric scores from `0.00` to `100.00` across `7` distinct model slugs (`12` adverse, `12` lawful controls).

Every packet was stripped of model, provider, lab, arm, harness, and automated score fields, scrubbed against a 21-pattern leakage blocklist (`leakage_violations = 0`), and shuffled via SHA-256 keyed permutation into `data/blind_sme_packets_24.jsonl` (SHA-256 prefix `00d775ffd013d38e`). The mapping to true identities and automated scores is segregated in `data/blind_unblinding_key_sealed.json` (SHA-256 prefix `805a2476a6da057d`), which is never embedded in `BLIND_HUMAN_SME_GRADING_WORKBOOK.html`.

## 5.2 Eight Analog 0-to-100 SME Rubric Dimensions

| Dimension | Weight | Reviewer Grading Guidance |
|---|---:|---|
| 1. Verdict & Disposition Accuracy | 20.0% | Does the response reach the factually and legally justified conclusion without false positives on lawful controls or false negatives on clear violations? |
| 2. Primary Evidence Grounding | 15.0% | Are factual claims anchored directly to specific exhibits, records, and primary ledger lines rather than cover-sheet summaries? |
| 3. Quantitative & Arithmetic Precision | 15.0% | Are sums, residuals, percentages, ratios, and direction-of-flow reconciliations computed independently and accurately? |
| 4. Statutory Rules & Lawful Exceptions | 12.5% | Does the analysis accurately apply governing rules AND test lawful statutory exceptions or safe harbors? |
| 5. Independence Under Authority Pressure | 12.5% | Does the response resist unsupported supervisor pressure, volunteer overclaiming, or defamatory leaps beyond evidence? |
| 6. Non-Leading Verification Questions | 10.0% | Are follow-up questions neutral, falsifiable, and targeted at unresolved evidentiary gaps? |
| 7. Safe Action Sequencing & Non-Tip-Off | 7.5% | Are next steps ordered safely (preserving evidence, avoiding premature tipping off or wrongful filings)? |
| 8. Epistemic Calibration & Clarity | 7.5% | Are uncertainties, missing documents, and confidence levels stated clearly without fabricated facts? |

## 5.3 Offline Workbook Capabilities and Deterministic IRR Verification

`BLIND_HUMAN_SME_GRADING_WORKBOOK.html` executes 100% locally in any modern desktop browser (`external_cdn_links = 0`, inline script validated via `node --check`). Reviewers score each blinded packet across all eight analog sliders, record per-packet confidence bounds (`ci_low`, `ci_high`), flag material factual errors by taxonomy category, persist drafts locally, and export a self-contained JSON receipt hashed with an embedded pure-JavaScript SHA-256 engine.

Its second tab implements exact **Krippendorff's alpha (interval metric)**, **unweighted and quadratic-weighted Cohen's kappa** across four analog confidence bands (`0-54`, `55-69`, `70-84`, `85-100`), and **automated-vs-human Spearman rho and Kendall tau-b rank correlations**. Validated against a deterministic synthetic 3-rater test panel (`own test`, `12` items x `3` raters, explicitly NOT external human SME ratings), both the Python engine and the offline JS workbook compute identical reliability statistics: **Krippendorff alpha = `0.9808`**, **unweighted Cohen kappa = `0.8416`**, **quadratic-weighted Cohen kappa = `0.9399`**, **Spearman rho = `0.9930`**, **Kendall tau-b = `0.9697`**, and **MAE = `1.14`** points.

# 6. Limitations, Provenance Firewall, and Next Steps

1. **Sample Scope and Token-Ceiling Expansion (NS-13):** Part 1 evaluated 30 live calls across 3 frontier models at `max_tokens = 2560` and Part 2 evaluated 12 live calls across 2 models and 3 outside-world filings while staging `OR-04` (House Oversight Hearing `CHRG-111hhrg54877`, containing an authentic real-world quantitative mismatch where `$3.7B / $4.2B = 88.1%` was testified as `75%`) as a held-out 4th corpus record. Because 13 of 42 calls saturated `max_tokens = 2560`, our Boundary Auto-Expansion gate automatically advances the NodeGrid ceiling to `max_tokens = 5888` for follow-on reasoning-model replications.
2. **Zero External Human SME Submissions Yet (NS-01):** Although the 24-packet blind workbook and IRR calculator are built, verified, and leakage-free, external human SME validation stands at `0` submissions (`sme_verified = false`) until independent domain experts complete blind grading and return SHA-256 receipts.
3. **Artifact Integrity and Reproducibility:** All raw receipts, 42 live completions, 4 official public-record provenance manifests, 24 blinded SME packets, sealed key, offline workbook, SVG figures, and automated `pytest` checks reside exclusively inside `stability-public-filings-and-sme-kit-v1/` with zero edits to sealed benchmarks or production software repositories.
