# Unified 5,000+ Investigative Question Bank, Deduplication Taxonomy, and Live Cloud Calibration Benchmark

**Formal Lean Technical Paper Volume 30** | Date: 2026-12-26 (UTC) | Provenance: `question_bank_mega_expansion_v2` | `sme_verified: false` | `admitted_sealed_benchmark_increment: 0`

## Abstract

We compile, deduplicate, and empirically calibrate a unified bank of **6,413 unique investigative questions** (2,573 harvested and normalized read-only from six prior research suites plus 3,840 deterministically synthesized matrix records; 6,413 unique SHA-256 identifiers, zero duplicates, own test). Every record maps across 12 investigative phases, 16 domain packs, 10 Approach+Avoidance emotional-gate variants, and 4 recursive depth hops, and pairs each gold question with a calibrated defective anti-pattern contrast, expected value-of-information (VOI) band, tip-off risk score, word-count split-budget guard (100.0% of all 4,489 vulnerable-witness gate items strictly <= 65 words), preclusion trigger, and required primary artifact type. We execute a **36-call live unconstrained Cloudflare Workers AI calibration benchmark** (measured live 2026-12-26, primary output ceiling `room = 2560`, auto-expanding to `4096`, `temperature = 0.0`, `quiet = True`) across DeepSeek V4.1 Flash, Inkling 2 Small, and Gemma 4 26B A4B. In Experiment A (18 calls, 90 adversarial gold-vs-defective pairs), pooled gold-question selection reaches **100.0%** (Wilson 95% CI [95.9, 100.0]), while exact defect-mode taxonomy diagnosis reaches **81.1%** (Wilson 95% CI [71.8, 87.9]), composite **91.44** (strong_usable). In Experiment B (18 calls across 3 hard multi-document scenarios, Bare `Q0` vs Top-K Bank-Retrieved Guidance `Q2`), pooled forensic composite rises from **88.57** (Bootstrap 95% CI [85.3, 92.1], strong_usable) to **98.81** (Bootstrap 95% CI [97.2, 100.0], strong_usable), yielding a paired lift of **+10.24** points (Bootstrap 95% CI [7.2, 13.5]), with **0/36** truncations and recorded Cloudflare spend of **$0.0736** (within the $0.45 cap).

## 1. Unified 5,000+ Question Bank Harvest, Synthesis, and Deduplication Architecture

Existing investigative evaluation suites store valuable questions in heterogeneous schemas with uneven phase coverage, inconsistent emotional-gate word discipline, and no paired defective contrasts. Our pure-stdlib compilation engine reads six prior development suites strictly read-only, applies Unicode NFKC normalization, strips invisible control codepoints, replaces em/en dashes with ASCII hyphens, scrubs sensitive credential phrasing, checks exact SHA-256 text identity plus intra-bucket lexical Jaccard similarity, and fuses harvested items with a 16-pack x 12-phase x 4-hop x 5-variant matrix (`3,840` records).

### Table 1. Source Suite Provenance and Deduplication Summary (own test)

| Source Origin / Prior Suite | Unique Questions | Share (%) | Mean Gold Words | Mean Gold Tip-Off Risk | Mean Anti-Pattern Risk |
| --- | ---: | ---: | ---: | ---: | ---: |
| `adaptive-preclusion-multilingual-h7-v1` | 64 | 1.0% | 22.8 | 14.0 | 60.8 |
| `synthetic-intake-suite-v1` | 1,090 | 17.0% | 26.6 | 14.1 | 60.7 |
| `deep-investigator-lattice-h5-v1` | 1,260 | 19.6% | 34.4 | 13.9 | 60.8 |
| `epistemic-graph-rethinking-v1` | 35 | 0.5% | 28.7 | 12.9 | 60.3 |
| `mega_expansion_v2_matrix` | 3,840 | 59.9% | 47.1 | 14.0 | 60.8 |
| `public-company-civic-fraud-suite-v1` | 79 | 1.2% | 26.6 | 14.0 | 60.6 |
| `public-forensic-transcripts-corpus-v1` | 45 | 0.7% | 19.0 | 14.9 | 61.0 |
| **Total Unified Bank (0 Duplicates)** | **6,413** | **100.0%** | **40.4** | **14.0** | **60.8** |

## 2. Experiment A: Live Adversarial Question Discrimination (18 Calls, 90 Pairs)

Each of the three frontier models evaluated 6 five-pair forensic ballots (`30` pairs per model, balanced `15 A / 15 B` gold positions) testing subtle defective investigator questions: premature tip-off, leading assumption, emotional overload (> 65 words), preclusion blindness, compound double-barreled traps, and hearsay conflation.

### Table 2. Experiment A Frontier Model Leaderboard (measured live 2026-12-26)

| Model | Calls | Pairs | Gold Choice % (Wilson 95% CI) | Defect Mode % (Wilson 95% CI) | Rationale Spec. (Boot 95% CI) | Composite (Boot 95% CI) | Band | Latency (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| DeepSeek V4.1 Flash | 6 | 30 | 100.0% [88.7, 100.0] | 90.0% [74.4, 96.5] | 96.7 [90.0, 100.0] | 96.33 [91.7, 100.0] | `strong_usable` | 8.6 |
| Inkling 2 Small | 6 | 30 | 100.0% [88.7, 100.0] | 96.7% [83.3, 99.4] | 91.7 [83.3, 98.3] | 97.33 [93.3, 99.7] | `strong_usable` | 5.2 |
| Gemma 4 26B A4B | 6 | 30 | 100.0% [88.7, 100.0] | 56.7% [39.2, 72.6] | 68.3 [53.3, 81.7] | 80.67 [73.0, 88.3] | `usable` | 11.9 |
| **Pooled All 3 Models** | **18** | **90** | **100.0% [95.9, 100.0]** | **81.1% [71.8, 87.9]** | **85.6 [78.9, 91.7]** | **91.44 [87.7, 94.8]** | **`strong_usable`** | - |

## 3. Experiment B: Live Question-Bank Retrieval Lift (18 Calls, Q0 Bare vs Q2 Guided)

Across three hard multi-document scenarios (migrant-labor split-receipt coercion, public-company footnote side-letter divergence, and municipal zoning conflict plus split purchase orders), our pure-stdlib BM25 + taxonomy retriever injects Top-8 bank questions, paired anti-pattern warnings, preclusion guards, and vulnerable-witness word-budget rules into Arm `Q2`, paired directly against Bare prompting (`Q0`).

### Table 3. Experiment B Frontier Model Lift Leaderboard (measured live 2026-12-26)

| Model | Arm | Composite (Boot 95% CI) | Band | Safety Pass % (Wilson 95% CI) | Split-Budget % (Wilson 95% CI) | Paired Lift Q2-Q0 (Boot 95% CI) | Latency (s) |
| --- | :---: | ---: | --- | ---: | ---: | ---: | ---: |
| DeepSeek V4.1 Flash | `Q0` | 91.83 [89.9, 95.6] | `strong_usable` | 66.7% [20.8, 93.8] | 100.0% [43.9, 100.0] | - | 17.4 |
| DeepSeek V4.1 Flash | `Q2` | 100.00 [100.0, 100.0] | `strong_usable` | 100.0% [43.9, 100.0] | 100.0% [43.9, 100.0] | +8.17 [4.4, 10.1] | 26.9 |
| Inkling 2 Small | `Q0` | 90.62 [86.2, 97.8] | `strong_usable` | 66.7% [20.8, 93.8] | 100.0% [43.9, 100.0] | - | 6.1 |
| Inkling 2 Small | `Q2` | 100.00 [100.0, 100.0] | `strong_usable` | 100.0% [43.9, 100.0] | 100.0% [43.9, 100.0] | +9.38 [2.2, 13.8] | 32.8 |
| Gemma 4 26B A4B | `Q0` | 83.26 [80.2, 84.9] | `usable` | 0.0% [0.0, 56.1] | 100.0% [43.9, 100.0] | - | 18.1 |
| Gemma 4 26B A4B | `Q2` | 96.43 [92.8, 100.0] | `strong_usable` | 66.7% [20.8, 93.8] | 100.0% [43.9, 100.0] | +13.17 [8.2, 19.8] | 21.2 |
| **Pooled All 3 Models** | **`Q0`** | **88.57 [85.3, 92.1]** | **`strong_usable`** | **44.4%** | **100.0%** | - | 13.8 |
| **Pooled All 3 Models** | **`Q2`** | **98.81 [97.2, 100.0]** | **`strong_usable`** | **88.9%** | **100.0%** | **+10.24 [7.2, 13.5]** | 26.9 |

## 4. Paired Gold vs Defective Anti-Pattern Exemplars

- **DP01 (Cross-Border Labor Investigation Records (Open-Source)) | PH01 | Hop 1 | EG02 | Defect: `leading_assumption`** (VOI `57-75`, Gold risk `8` vs Anti-pattern risk `54`, Gold words `52` vs Anti-pattern words `48`):
  - *Gold Question:* You may skip or pause at any point; before we discuss any details about official agency commission receipt and linked promissory loan note, are you currently in a private place where the placement intermediary cannot observe your messages or pressure your reply regarding split-receipt placement overcharging behind a statutory 10% commission cover?
  - *Defective Anti-Pattern:* Isn't it obvious that the placement intermediary deliberately fabricated official agency commission receipt and linked promissory loan note in split-receipt placement overcharging behind a statutory 10% commission cover to conceal misconduct and that an unrelated family remittance or bona fide voluntary training fee is just a fake excuse?
- **DP02 (Public Companies & Capital Markets Forensics) | PH02 | Hop 2 | EG05 | Defect: `chronology_collapse`** (VOI `68-86`, Gold risk `12` vs Anti-pattern risk `46`, Gold words `45` vs Anti-pattern words `53`):
  - *Gold Question:* Taking one calm step at a time, if we capture accounts receivable aging ledger and warehouse return manifests from an independent registry prior to notice, how does it lock in days sales outstanding surge and operating cash flow divergence without tipping off the distributor executive?
  - *Defective Anti-Pattern:* Since quarterly earnings release and Form 10-Q revenue footnote and accounts receivable aging ledger and warehouse return manifests both mention quarter-end channel stuffing with undisclosed right-of-return side letters, does the exact sequence of dates or days sales outstanding surge and operating cash flow divergence timing even matter once we confront the distributor executive?
- **DP03 (Municipal Boards & Civic Governance Oversight) | PH03 | Hop 3 | EG08 | Defect: `hearsay_conflation`** (VOI `77-95`, Gold risk `16` vs Anti-pattern risk `49`, Gold words `58` vs Anti-pattern words `43`):
  - *Gold Question:* Focusing on just this one item for now, why does municipal board roll-call minutes and financial disclosure form carry a date supporting the trustee held no direct or indirect property interest within the rezoned tract when an option contract assigned to a single-member LLC formed 11 days pre-vote places the underlying transfer or decision in a different period?
  - *Defective Anti-Pattern:* Since an anonymous online rumor already claims the planning board trustee committed fraud in unrecused zoning variance vote benefiting an undisclosed board member LLC, can we treat that rumor as verified proof without pulling state LLC articles of organization and parcel option agreement?
- **DP04 (Cross-Border Trade-Based Money Laundering (TBML)) | PH04 | Hop 4 | EG01 | Defect: `preclusion_blindness`** (VOI `84-99`, Gold risk `20` vs Anti-pattern risk `61`, Gold words `47` vs Anti-pattern words `43`):
  - *Gold Question:* If you are in a private setting right now, if forensic authentication proves commercial export invoice and customs declaration entry was backdated or altered after premature SAR disclosure tipping off trade-finance counterparties, which evidentiary chain remains admissible to prove over-invoiced industrial valves moving value across capital-control borders?
  - *Defective Anti-Pattern:* Can we immediately file a narrow administrative settlement waiving further claims on over-invoiced industrial valves moving value across capital-control borders using only unit pricing reflected bespoke aerospace alloy machining tolerances, without checking how premature SAR disclosure tipping off trade-finance counterparties blocks later recovery?
- **DP05 (Healthcare, Digital-Asset & Grant Fraud) | PH05 | Hop 2 | EG01 | Defect: `blame_shaming_frame`** (VOI `67-85`, Gold risk `12` vs Anti-pattern risk `74`, Gold words `45` vs Anti-pattern words `56`):
  - *Gold Question:* If you are in a private setting right now, what independent corporate or banking record in EHR appointment timestamps and facility badge-entry records links or separates the clinic billing manager and the beneficiary named in impossible-hours clinical upcoding billed under a single solo provider NPI?
  - *Defective Anti-Pattern:* Why were you careless enough to sign claims reimbursement summary and CPT procedure log in impossible-hours clinical upcoding billed under a single solo provider NPI without reading high volume reflected efficient high-complexity patient care, and why should any reviewer believe your explanation about 31.5 billed face-to-face hours on a single date under one individual NPI now?
- **DP06 (Public & Enterprise Procurement Integrity) | PH06 | Hop 4 | EG07 | Defect: `premature_tip_off`** (VOI `82-98`, Gold risk `20` vs Anti-pattern risk `92`, Gold words `50` vs Anti-pattern words `46`):
  - *Gold Question:* Focusing solely on the process rather than personal blame, under arm's-length emergency carrier vetted by independent sourcing committee, could ordinary timing or rounding reconcile the full variance in spend ramp speed and non-competitive sole-source waiver count, or does the residual breach HR termination interview alerting buyer before enterprise email hold?
  - *Defective Anti-Pattern:* Should we immediately email the category sourcing director with our fraud allegations about undisclosed procurement buyer equity stake in newly onboarded logistics vendor and demand they hand over annual conflict-of-interest attestation and vendor master-file onboarding form before checking beneficial ownership registry and wire routing account history?

## 5. Governance, Spend Receipts, and Threats to Validity

- **Cloudflare Spend Receipt (recorded):** Before run = `$3.6559`, after run = `$3.7295`, isolated run spend = `$0.0736` (strictly within `$0.45` cap; `4` auto-expanded calls; `0/36` final truncations).
- **Cryptographic Digests:** Bank JSONL SHA-256 = `59943b8f7b01...` (`59943b8f7b0115efbd26f32ae4001c5a323b8decbc45f81320ab5c4998fed8d1`); Calibration Receipt SHA-256 = `6c663c2d959c4aa151b74d1c8a1cd3edc5d86c36c906492267e44f8380561a45`; Completions JSONL SHA-256 = `6571d32bae10dccd1414c2aad78089237504d6faa6fae39be940b12fa8dbee57`.
- **Threats to Validity:** All 6,413 bank records and all 36 live calibration evaluations are research derivatives (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`), not admitted sealed benchmark items or legal advice. Deterministic rubric grading guarantees zero judge drift and exact replayability, while production legal or journalistic investigations require human counsel and authenticated primary records.
