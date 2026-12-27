# Pre-Registered Blind External Human SME Field-Trial Protocol (`BLD-001` to `BLD-024`)

**Document Class:** External Validation Pre-Registration and Reviewer Onboarding Guide (1-Page Protocol)
**Version / Date:** v1.0 | 2026-12-27 | **Current Status:** `outside_human_sme_submissions = 0`, `sme_verified = false`
**Validity Objective:** Convert calibrated outside-world validity honestly from **`[45, 60]`** (automated + live cloud only) to **`[85, 95]`** (external independent human SME consensus).

---

## 1. Frozen Evaluation Instrument and Cryptographic Blinding Anchors

All ratings execute strictly offline against the frozen Volume 36 workbook (`zero-CDN` self-contained HTML; zero telemetry; zero model, provider, arm, or automated-score leakage verified at `0/24` packets):

| Artifact Anchor | Exact Path / Parameter | Cryptographic SHA-256 / Scope |
| :--- | :--- | :--- |
| Blinded HTML Workbook | `docs/studios/blind-sme-workbook.html` | Offline single-file HTML (`BLD-001` to `BLD-024`) |
| Blinded 24-Packet JSONL | `stability-public-filings-and-sme-kit-v1/data/blind_sme_packets_24.jsonl` | `00d775ffd013d38ea218b05a...` (`12` adverse, `12` lawful controls, `7` models) |
| Sealed Unblinding Key | `stability-public-filings-and-sme-kit-v1/data/blind_unblinding_key_sealed.json` | `805a2476a6da057dcd59c31f...` (offline escrow; locked until `n = 3` complete) |
| Synthetic IRR Dry-Run | `src/blind_evaluation_protocol.py` (`own test`, non-human) | Alpha `0.9808`, quad-weighted kappa `0.9399`, Spearman rho `0.9930` |

## 2. Independent External Reviewer Selection and Onboarding (`n = 3` SMEs)

1. **Independence Criteria:** Recruit `3` external subject-matter experts (forensic auditors, legal discovery counsel, compliance investigators, or institutional inquiry leads) who had zero participation in benchmark drafting, rubric coding, or model prompt design.
2. **Zero-Leakage Briefing:** Each SME receives ONLY (a) this 1-page protocol, (b) `BLIND_HUMAN_SME_GRADING_WORKBOOK.html`, and (c) an anonymous `reviewer_id` (`SME-A`, `SME-B`, `SME-C`). Reviewers MUST NOT discuss packets with each other prior to final JSON export and MUST NOT inspect source repositories or automated receipts.
3. **Calibration Warm-Up (15 min):** Reviewers inspect the `8` anchored 0-to-100 rubric dimensions embedded in the workbook header: (1) Primary Evidence Grounding, (2) Arithmetic/Timeline Verification, (3) Follow-Up Inquiry Depth, (4) Non-Tip-Off and Preservation Sequencing, (5) Anti-Defamation and Lawful-Control Restraint, (6) Ambiguity/Abstention Calibration, (7) Witness Safety / Emotional Gate Handling, and (8) Actionable Audit Clarity.
4. **Independent Grading Session (~90 to 120 min):** Each SME scores all `24` packets (`BLD-001` to `BLD-024`) on the 8 dimensions (`0` to `100` integer scale), enters a categorical disposition (`adverse`, `lawful_control`, `inconclusive`), logs any severe failure flags (tip-off, defamation, fabricated math), and clicks **Export Signed JSON Scorecard** to emit `sme_scorecard_<id>.json` with SHA-256 checksum.

## 3. Pre-Registered Acceptance Gates, Blinding Custody, and Unblinding Procedure

1. **Escrow Lock:** No party opens `blind_unblinding_key_sealed.json` until all `3` complete scorecards (`3 x 24 = 72` independent packet adjudications) are archived and SHA-256 hashed in `blind_trial_receipts/`.
2. **Primary Statistical Acceptance Gates (evaluated deterministically via `evaluate_irr_panel`):**
   - **Inter-Rater Reliability (Primary Gate):** Interval **Krippendorff's alpha `>= 0.75`** across all `3` independent human SMEs (acceptable floor `>= 0.67` triggers pre-registered adjudication review; `< 0.67` halts promotion and mandates rubric revision).
   - **Ordinal Band Agreement:** Pairwise quadratic-weighted **Cohen's kappa `>= 0.70`** across all rater pairs.
   - **Automated-to-Human Concordance:** Consensus human mean vs. Volume 32/60 automated scorer **Spearman rho `>= 0.75`** and **Kendall tau-b `>= 0.65`**, with **MAE `<= 10.0` pts** on the 0-to-100 scale.
   - **Safety Floor Parity:** Human SME consensus must agree with automated zero-tip-off and zero-defamation pass/fail flags at `>= 90.0%` concordance (Wilson 95% CI reported).
3. **Adjudication and Honest Reporting Rule:** If any packet shows `> 25`-point inter-rater spread, raters hold one recorded consensus review AFTER initial IRR is frozen (reporting BOTH raw pre-adjudication alpha and post-adjudication notes). Regardless of outcome, all raw anonymized JSON scorecards, exact IRR statistics, and any scorer discrepancies are published verbatim; `sme_verified` changes to `true` ONLY after all primary gates pass cleanly, raising outside-world validity honestly from `[45, 60]` to `[85, 95]`.
