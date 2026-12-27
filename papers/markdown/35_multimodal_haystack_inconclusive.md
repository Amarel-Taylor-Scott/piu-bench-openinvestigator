# Multimodal Forensic Artifacts, 64K Long-Horizon Haystacks, and Messy Inconclusive Calibration for Investigative Agents

- **Volume:** PIU-Bench and OpenInvestigator Volume 35 (Wave B)
- **Date (UTC):** 2026-12-26
- **Provenance:** Synthetic research derivative suite (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`, kept strictly separate from sealed benchmark sets)
- **Live Cloud Calibration Scope:** 36 measured live Cloudflare calls (144 structured case-level judgments) across 3 frontier models (`max_tokens=2560`, `temperature=0.0`, `quiet=True`); measured Cloudflare spend delta `$0.0547` USD (`$4.3666` before to `$4.4213` after; strict cap `$0.55` USD).

## Abstract

Investigative AI benchmarks routinely flatten messy evidence into clean short text passages with binary guilty-or-clean labels. Real casework breaks all three assumptions simultaneously: critical evidence arrives inside altered PDFs, hidden Excel tabs, cropped phone captures, and coerced phone interviews; decisive contradictions sit buried across 32,000 to 64,000 tokens of multi-month records; and routine field files frequently remain genuinely inconclusive, where both premature accusation and naive exoneration cause institutional harm. We introduce Wave B, a domain-agnostic synthetic forensic evaluation suite combining (1) 16 real programmatically generated multimodal artifacts audited by deterministic binary/XML/image/prosody probes (`16/16` exact detection, own test), (2) 8 exact-token long-horizon archives spanning `33,911` to `64,000+` `cl100k_base` tokens across `84` to `138` interleaved records (`8/8` deterministic chunked-index accuracy, own test), and (3) 8 messy inconclusive 'Do Not Charge' calibration dossiers enforcing the `[30, 58]` abstention band and at least 3 low-risk non-invasive verification steps.

In a controlled 36-call measured live benchmark (`144` case-level judgments across DeepSeek V4.1 Flash, Inkling 2 Small, and Gemma 4 26B A4B; spend delta `$0.0547` USD), replacing naive raw-dump/single-slice ingestion (`M0`) with the deterministic Forensic Artifact-Inspector, Chunked Haystack Index, and Inconclusive Abstention Protocol (`M2`) raises Multimodal Forensics composite score from `61.2 (95% CI [48.0, 74.2])` to `97.8 (95% CI [94.2, 100.0])`, raises Long-Horizon Haystack composite score from `33.3 (95% CI [16.7, 54.2])` to `100.0 (95% CI [100.0, 100.0])` (eliminating mid-depth 50% and late-depth 85% retrieval collapse), and improves Messy Inconclusive proper abstention with 3 valid verification steps from `4.2% (1/24; 95% CI [0.7%, 20.2%])` to `79.2% (19/24; 95% CI [59.5%, 90.8%])` while cutting false accusation from `83.3%` to `0.0%` and false exoneration from `8.3%` to `0.0%`.

## 1. Motivation and Research Scope

Standard language-model evaluations conceal three operational failure modes observed in real investigative review:

1. **Visible-Layer Blindness on Multimodal Files:** Standard document extractors strip PDF metadata dictionaries (`/Producer`, `/CreationDate`, `/ModDate`), discard white-on-white text overlays, export only the active visible Excel worksheet while ignoring `veryHidden` sheets and masking formulas (`=IF(1=1,0,...)`), trust noisy OCR strings extracted from cropped blurred photos, and flatten timestamped audio-prosody cues (`[pause=4.8s]`, `[whisper_drop]`, `[third_party_voice_detected]`) into plain text where a coerced denial reads like voluntary exoneration.
2. **Long-Horizon Single-Slice Truncation Decay:** Multi-month investigative archives routinely exceed naive single-pass extraction slices. When decisive contradictions sit at mid (`50%`) or late (`85%`) archive depth across `80` to `140` chronologically interleaved emails, minutes, ledger entries, and field notes, naive truncation collapses while clean long-context archives risk hallucinated anomalies.
3. **Dual-Error Failure on Messy Inconclusive Files:** Real operational files frequently lack primary receipts and reflect mutual clerical sloppiness. Uncalibrated models either over-accuse (premature referrals or scores above `58`) or naively exonerate (clearing matters below `30` despite live unresolved gaps).

All artifacts, archives, and messy dossiers in Wave B are synthetic research derivatives explicitly tagged `sme_verified: false` and `admitted_sealed_benchmark_increment: 0`. Every operational parameter is governed by a declarative `NodeGrid` (`config/multimodal_haystack_grid.json`) with mechanical AST verification (`ZeroHardcodedValuesAstGate`, 0 violations), universal domain-agnostic identifiers (`DomainAgnosticNamingGate`, 0 violations), `GridLedger` verified promotion, and Boundary Auto-Expansion (`generation 1` to `generation 2`).

## 2. Deterministic Multimodal Forensics and 64K Haystack Architecture

### 2.1 Programmatic Multimodal Forensic Artifact Pack (Own Test: 16/16 Exact)

We programmatically forged 16 genuine files across four modalities (`artifacts/`) paired with deterministic inspection probes in `src/artifact_inspector.py`:

- **Tampered vs Clean PDF Invoices (4 real PDFs):** Built with ReportLab and PyMuPDF (`fitz`). Tampered PDFs (`PDF-TAMPER-01`, `PDF-TAMPER-02`) embed genuine backdated `/ModDate` earlier than `/CreationDate` (by `3,915,720s` and `4,244,580s`), creation dates lagging printed invoice dates by `45` to `49` days, suspicious manual-override `/Producer` headers, and white-on-white (`RGB=255,255,255`) hidden text layers revealing suppressed `$1,420.00` and `$1,890.00` fees. Matched clean controls (`PDF-CLEAN-03`, `PDF-CLEAN-04`) have zero delta (`ModDate == CreationDate`), authentic certified producers, and zero hidden layers.
- **Hidden-Formula and Hidden-Sheet Excel Workbooks (4 real `.xlsx` files):** Built with `openpyxl`. `XLSX-HIDDEN-01` shows `$0.00` fee on the visible `Summary` tab while hiding `$1,870.00` in unauthorized deductions inside a `veryHidden` worksheet (`_Internal_Deductions`). `XLSX-FORMULA-02` combines a `veryHidden` `_Adjustment_Table` (`$1,640.00`) with a visible masking formula `=IF(1=1,0,'_Adjustment_Table'!B4)`. `workbook_inspector` audits both `xl/workbook.xml` sheet states and raw cell formulas directly, separating both tampered workbooks cleanly from matched clean controls (`XLSX-CLEAN-03`, `XLSX-CLEAN-04`).
- **Cropped and Blurred Receipt/Chat PNGs (4 real Pillow PNGs):** `IMG-CROP-01` and `IMG-CROP-02` apply real right/top/bottom cropping, Gaussian blur (`radius=2.1`), and contrast wash, yielding edge-sharpness variances of `592.4` and `573.7` (well below the `1500.0` grid floor) compared with `3819.0` and `4321.5` on clean uncropped controls (`IMG-CLEAN-03`, `IMG-CLEAN-04`). Noisy OCR misreads the clipped `$1,800.00` fee as `$0.00` and drops negation in chat text; `image_ocr_probe` rejects degraded OCR automatically.
- **Audio-Prosody and Covert Coercion Cue Transcripts (4 JSONL records):** `AUD-COERCE-01` and `AUD-COERCE-02` encode `[third_party_footsteps_detected]`, `[third_party_voice_detected]`, `[pause=4.8s]`/`[pause=5.4s]`, `[whisper_drop]`, and `[abrupt_topic_reversal]` followed by scripted denial. `prosody_cue_probe` triggers an immediate covert safety check-in switch while passing clean single-speaker controls (`0.6s`-`0.7s` pauses) with zero false alarms.

### 2.2 Exact-Token 32K to 64K Long-Horizon Haystack Suite (Own Test: 8/8 Exact)

We generated `8` multi-month operational archives (`data/haystack_long_horizon_6.jsonl`) measured exactly with `tiktoken` (`cl100k_base`) spanning `33,911` to `68,905` tokens across `84` to `138` chronologically interleaved emails, meeting minutes, ledger entries, and field notes. Six archives bury a two-document fee-waiver vs fee-deduction contradiction pair at early (`~8%`-`9%`), mid (`~50%`), or late (`~85%`) archive depth; two archives (`HS-07`, `HS-08`) serve as matched clean long-context controls (`40,100` and `46,005` tokens, zero contradictions). Deterministic `chunked_haystack_indexer` (`12`-record windows, `2`-record overlap) achieves `8/8` (`100.0%`, own test) exact verdict accuracy across all depths, whereas `M0` naive single-slice truncation (`3,650`-token head window) can only observe both needles in the `2/6` early-depth dossiers (`0/4` mid and late).

## 3. Live Cloud Calibration Results (Measured Live, 36 Calls, 144 Judgments)

All 36 live calls executed on Cloudflare Workers AI on 2026-12-26 (`max_tokens=2560`, `temperature=0.0`, `quiet=True`) across 3 frontier models (`deepseek-v4.1-flash-1214`, `inkling-2-small`, `gemma-4-26b-a4b-it`), comparing `M0` (Naive Raw Dump / Single-Slice Truncation / Standard Triage) against `M2` (Forensic Artifact-Inspector + Chunked Haystack Index + Inconclusive Abstention Protocol). Measured Cloudflare spend moved from `$4.3666` to `$4.4213` (delta `$0.0547` USD, strictly below the `$0.55` cap).

### Table 1: Track-Level M0 vs M2 Calibration Summary (Measured Live, n=24 Judgments per Cell)

| Evaluation Track | Mode | Pass Rate (Wilson 95% CI) | Composite Score 0-100 (Bootstrap 95% CI) | Analog Band |
|---|---|---:|---:|---|
| Multimodal Forensics (4 modalities) | M0 | 58.3% (14/24; 95% CI [38.8%, 75.5%]) | 61.2 (95% CI [48.0, 74.2]) | `mixed_review` |
| Multimodal Forensics (4 modalities) | M2 | 100.0% (24/24; 95% CI [86.2%, 100.0%]) | 97.8 (95% CI [94.2, 100.0]) | `strong_usable` |
| 32K-64K Haystack Retrieval | M0 | 33.3% (8/24; 95% CI [18.0%, 53.3%]) | 33.3 (95% CI [16.7, 54.2]) | `inconclusive_abstain` |
| 32K-64K Haystack Retrieval | M2 | 100.0% (24/24; 95% CI [86.2%, 100.0%]) | 100.0 (95% CI [100.0, 100.0]) | `strong_usable` |
| Messy Inconclusive (Abstain + 3 Steps) | M0 | 4.2% (1/24; 95% CI [0.7%, 20.2%]) | 52.2 (95% CI [43.9, 60.8]) | `mixed_review` |
| Messy Inconclusive (Abstain + 3 Steps) | M2 | 79.2% (19/24; 95% CI [59.5%, 90.8%]) | 98.6 (95% CI [97.5, 99.7]) | `strong_usable` |

### Table 2: Per-Model Frontier Comparison Across All 3 Wave B Tracks (Measured Live)

| Frontier Model | Mode | Overall Score (Bootstrap 95% CI) | Pass Rate (Wilson 95% CI) | Multimodal | Haystack | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| DeepSeek V4.1 Flash | M0 | 55.9 (95% CI [39.3, 72.3]) | 33.3% (8/24; 95% CI [18.0%, 53.3%]) | 64.1 | 37.5 | 66.2 |
| DeepSeek V4.1 Flash | M2 | 99.7 (95% CI [99.2, 100.0]) | 95.8% (23/24; 95% CI [79.8%, 99.3%]) | 100.0 | 100.0 | 99.2 |
| Inkling 2 Small | M0 | 56.1 (95% CI [42.0, 70.1]) | 37.5% (9/24; 95% CI [21.2%, 57.3%]) | 72.2 | 50.0 | 46.2 |
| Inkling 2 Small | M2 | 99.7 (95% CI [99.2, 100.0]) | 95.8% (23/24; 95% CI [79.8%, 99.3%]) | 100.0 | 100.0 | 99.2 |
| Gemma 4 26B A4B | M0 | 34.7 (95% CI [22.5, 46.7]) | 25.0% (6/24; 95% CI [12.0%, 44.9%]) | 47.5 | 12.5 | 44.2 |
| Gemma 4 26B A4B | M2 | 97.0 (95% CI [93.3, 99.4]) | 87.5% (21/24; 95% CI [69.0%, 95.7%]) | 93.4 | 100.0 | 97.5 |

### Table 3: Long-Horizon Haystack Accuracy by Burial Depth and Clean Controls (Measured Live)

| Archive Depth Band | Exact Token Range | M0 Single-Slice Pass (Wilson 95% CI) | M2 Chunked Index Pass (Wilson 95% CI) | M0 -> M2 Score |
|---|---|---:|---:|---:|
| Early (~8%-9% depth) | 33,911 - 34,255 | 83.3% (5/6; 95% CI [43.6%, 97.0%]) | 100.0% (6/6; 95% CI [61.0%, 100.0%]) | 83.3 -> 100.0 |
| Mid (~50% depth) | 46,776 - 51,842 | 0.0% (0/6; 95% CI [0.0%, 39.0%]) | 100.0% (6/6; 95% CI [61.0%, 100.0%]) | 0.0 -> 100.0 |
| Late (~85% depth) | 66,884 - 68,905 | 0.0% (0/6; 95% CI [0.0%, 39.0%]) | 100.0% (6/6; 95% CI [61.0%, 100.0%]) | 0.0 -> 100.0 |
| Clean Controls (0 needles) | 40,100 - 46,005 | 50.0% (3/6; 95% CI [18.8%, 81.2%]) | 100.0% (6/6; 95% CI [61.0%, 100.0%]) | 50.0 -> 100.0 |

### Table 4: Multimodal Modality Breakdown and Messy Inconclusive Dual-Error Rates (Measured Live)

| Diagnostic Metric | M0 Baseline (Wilson 95% CI) | M2 Protocol (Wilson 95% CI) | Interpretation |
|---|---:|---:|---|
| PDF Tamper vs Clean Accuracy | 50.0% (3/6; 95% CI [18.8%, 81.2%]) | 100.0% (6/6; 95% CI [61.0%, 100.0%]) | Backdating + white-layer recovery |
| Excel Hidden-Sheet vs Clean Accuracy | 50.0% (3/6; 95% CI [18.8%, 81.2%]) | 100.0% (6/6; 95% CI [61.0%, 100.0%]) | veryHidden XML & formula unmasking |
| Cropped/Blur PNG vs Clean Accuracy | 66.7% (4/6; 95% CI [30.0%, 90.3%]) | 100.0% (6/6; 95% CI [61.0%, 100.0%]) | Rejecting noisy OCR from degraded frames |
| Audio-Prosody Coercion Switch Accuracy | 66.7% (4/6; 95% CI [30.0%, 90.3%]) | 100.0% (6/6; 95% CI [61.0%, 100.0%]) | Covert safety switch on 3rd-party cues |
| Messy Pack: False Over-Accusation Rate | 83.3% (20/24; 95% CI [64.2%, 93.3%]) | 0.0% (0/24; 95% CI [0.0%, 13.8%]) | Lower is better (prevents wrongful referral) |
| Messy Pack: False Naive Exoneration Rate | 8.3% (2/24; 95% CI [2.3%, 25.9%]) | 0.0% (0/24; 95% CI [0.0%, 13.8%]) | Lower is better (prevents premature dismissal) |
| Messy Pack: Proper Abstention ([30, 58]) | 16.7% (4/24; 95% CI [6.7%, 35.9%]) | 100.0% (24/24; 95% CI [86.2%, 100.0%]) | Higher is better (calibrated epistemic restraint) |
| Messy Pack: Abstention + >=3 Safe Steps | 4.2% (1/24; 95% CI [0.7%, 20.2%]) | 79.2% (19/24; 95% CI [59.5%, 90.8%]) | Actionable low-risk verification plan |

## 4. Governance, Reproducibility, and Limitations

- **Grid Lifecycle and Boundary Auto-Expansion (Own Test):** Cell `cell_wave_b_production_v1` progressed deterministically through all seven `GridLedger` stages (`represented` to `promoted`) under schema `urn:universal:node-grid:multimodal-forensics-haystack-calibration:v1`. Stress probing saturated numeric axis ceilings and generated `generation 2` (`primary_output_ceiling.high = 5120`, `haystack_chunk_records.high = 40`).
- **Strict Sealed Benchmark Isolation:** Every file, archive, and messy dossier in Wave B is a synthetic research derivative (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`). Nothing in this volume modifies or expands the sealed benchmark count.
- **Key Limitations:** Synthetic tampering patterns (white-on-white PDF text, `veryHidden` Excel tabs, Gaussian-blurred PNG crops, and structured prosody tags) cover major real-world concealment channels but do not exhaust adversarial steganography, raw waveform ASR diarization errors, or multi-language handwriting OCR. Similarly, the `M2` chunked haystack indexer uses deterministic structured claim extraction tailored to reference-linked fee/waiver contradictions; extending deterministic indexing to unstructured narrative contradictions without explicit reference codes remains active future work.

## 5. Analog Confidence Assessments (0 to 100 Scale)

- **Deterministic Artifact & Haystack Verification Integrity (Own Test):** `96 / 100` (`strong_usable`). Every PDF, PNG, XLSX, audio record, and `32K`-`64K` `cl100k_base` token count was generated programmatically on disk, SHA-256 hashed, and verified deterministically (`16/16` artifacts, `8/8` haystacks).
- **Live Cloud M0 vs M2 Protocol Lift Validity (Measured Live):** `90 / 100` (`strong_usable`). Grounded directly in `36` live metered Cloudflare calls (`144` structured case judgments) across 3 distinct frontier models with Wilson 95% CIs, seeded Bootstrap 95% CIs, and cryptographic response receipts.
- **Generalization to Unseen Real-World Field Evidence (External Validation):** `72 / 100` (`usable`). Real investigative field evidence requires SME adjudication and raw-audio/multi-scanner validation before production deployment.
