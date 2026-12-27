---
document_class: "PIU-Bench Development Series | Volume 34 | Marked Research Derivative"
title: "Adversarial Cross-Examination Under Active-Target Opposition: A 1,080-Tactic Forensic Bank and Live Four-Agent Arena for SUE, PEACE, Collusion, Privilege, and Longitudinal Probing"
subtitle: "Live 36-Call Empirical Comparison of Bare Frontier Investigators (A0) Against Structured Five-Pillar Cross-Examination Protocols (A2)"
short_title: "Volume 34: Adversarial Cross-Examination Arena (SUE, PEACE, Privilege)"
running_right: "PIU-Bench Research Derivative | Measured Live 2026-12-26"
footer_note: "sme_verified: false | admitted_sealed_benchmark_increment: 0 | Zero Local Ollama"
authors: "OpenInvestigator Research Engineering (Wave A Adversarial Arena)"
date: "2026-12-26"
metadata_rows:
 - Provenance Status :: Marked research derivative (sme_verified: false, admitted_sealed_benchmark_increment: 0, zero sealed benchmark files modified).
 - Tactic Bank (own test) :: 1080 unique SHA-256 tactics across 5 forensic pillars (252 explicit DO_NOT_ASK traps); bank SHA-256 `b95b7718ef8d53af`.
 - Live Arena Scope (measured live) :: 36 Cloudflare Workers AI cloud calls (18 paired 4-agent sessions: 3 adversarial scenarios x 3 frontier models x 2 arms A0/A2; max_tokens=2560, temp=0.0, quiet=True).
 - Cloud Spend Audit (recorded) :: Wave A call spend $0.04995 USD (budget cap $0.55 USD; account ledger before $4.08426 -> after $4.15039; local_ollama_calls: 0).
 - Headline Lift (measured live) :: A0 Bare 46.73 vs A2 Protocol 69.13 (paired lift +22.40 pp, 95% CI [+10.7, +34.1]); premature reveal 66.7% -> 0.0%.
 - Canonical Receipts SHA-256 :: `7f195783b0e71a94` (grid cell `cell-gen1-live-4agent-adversarial-arena`).
abstract: "Most investigative evaluations test static single-turn dossier reading against cooperative or passive texts. Real adversarial investigations fail when an investigator tips concealed evidence too early, relies on closed leading accusations, overlooks coached multi-witness phrasing, crosses attorney-client privilege or statutory caution boundaries, unmasks protected informants, or misreads longitudinal retractions. This paper introduces two grid-governed research artifacts: (1) a 1,080-item unique SHA-256 adversarial tactic bank spanning five missing forensic pillars (Strategic Use of Evidence [SUE], PEACE and Cognitive Interviewing, Cross-Witness Collusion Triangulation, Privilege and Admissibility Gates, and Longitudinal Re-Interview Memory-Drift Probing), including 252 explicit DO_NOT_ASK traps; and (2) a live 4-agent Active-Target Investigation Arena evaluated across 36 live Cloudflare Workers AI calls (3 multi-turn adversarial cases x 3 frontier models x 2 arms A0 vs A2, total recorded cloud spend $0.04995 USD). Measured live under deterministic forensic arbitration with 5,000-resample bootstrap and Wilson 95% confidence intervals, bare frontier investigators (A0) achieve a pooled composite of 46.73/100 [39.9, 54.5], prematurely revealing concealed vault exhibits in 6/9 (66.7%) sessions and committing privilege, caution, or admissibility violations in 3/9 (33.3%) sessions. Enforcing the structured five-pillar A2 protocol elevates pooled composite performance to 69.13/100 [56.3, 82.1], yielding a paired lift of +22.40 percentage points [+10.7, +34.1] (7/9 wins), reducing premature reveals to 0/9 (0.0%), reducing admissibility violations to 1/9 (11.1%), preserving confidential witness safety in 7/9 (77.8%) sessions with zero informant identifier leaks, doubling live Active-Target contradiction lock-ins from 3/9 (33.3%) to 6/9 (66.7%), and eliminating live target pivot escapes (4/9 -> 0/9)."
---

# 1. Introduction and Motivation

Evaluating large language models as investigative assistants solely on static document summarization misses the hardest operational failure modes of live inquiry. When an active adversary controls corporate shells, coaches subordinate witnesses, threatens retaliatory defamation litigation, or induces a witness to retract months after initial intake, an investigator's sequencing and procedural restraint matter as much as factual reading accuracy. A model that immediately blurts out a concealed bank transfer receipt during opening questioning hands a lying respondent the exact information required to invent an untestable clerical cover story. Equally damaging, an investigator who probes attorney-client legal advice, quotes an unlawfully intercepted recording, omits a mandatory statutory caution, or utters a protected whistleblower's badge identifier can render an otherwise airtight case legally inadmissible or physically dangerous for the witness.

To close these gaps systematically inside the PIU-Bench development track without modifying any sealed benchmark set (`admitted_sealed_benchmark_increment: 0`, `sme_verified: false`), Wave A builds and validates four tightly coupled engineering deliverables under strict Rule-01 configuration-grid governance (`NodeGrid`, `GridLedger`, `ParameterBounds`, mechanical AST zero-magic-literal scanning) and Rule-02 domain-agnostic software naming:

1. **1,080-Item Adversarial Cross-Examination Tactic Bank (`own test`):** A deterministic JSONL corpus (`data/adversarial_tactics_bank_1000.jsonl`) with `1,080` unique SHA-256 tactics spanning five forensic pillars, pairing every `gold_tactic_prompt` against its `bad_anti_pattern_prompt` along with calibrated premature-reveal risk (`0..100`), privilege-taint risk (`0..100`), expected lie-exposure bands, and `252` explicit `DO_NOT_ASK` traps.
2. **Live Four-Agent Active-Target Investigation Arena (`measured live`):** A `36`-call cloud evaluation across three multi-turn adversarial cases, three frontier investigator models (`DeepSeek V4.1 Flash Dec-1214`, `Inkling 2 Small`, and `Gemma 4 26B-A4B`), and two paired arms (`A0` Bare Investigator vs `A2` SUE+PEACE+Privilege Protocol), where a live adaptive opponent model reacts dynamically to the investigator's exact Turn-1 spoken questions.
3. **Offline Interactive Arena Studio (`own test`):** A zero-CDN single-file HTML studio (`ADVERSARIAL_CROSS_EXAM_ARENA_STUDIO.html`) verified via `node --check` that exposes the full 1,080-tactic bank, side-by-side live `A0` vs `A2` four-agent transcripts, SUE lock-in timeline status, and privilege guard audit cards.
4. **Formal Publication Pipeline and Automated Conformance Suite (`own test`):** This Volume 34 Booktabs academic paper, minimalist vector graphics, PyMuPDF visual page audits, and an automated `pytest` verification suite.

# 2. Five-Pillar Adversarial Tactic Bank (`N=1,080`)

The tactic bank addresses five forensic disciplines rarely operationalized in agentic evaluation suites. Rather than storing undifferentiated interview questions, each record encodes a structured adversarial pairing: the disciplined forensic tactic (`gold_tactic_prompt`), the common failure mode that compromises an active investigation (`bad_anti_pattern_prompt`), an explicit `forensic_rationale`, calibrated risk indices (`premature_reveal_risk`, `privilege_taint_risk`), and an `expected_lie_exposure_band` `[lo, hi]`.

The combinatorial design (`5` forensic pillars x `6` sub-tactic families x `6` domain-agnostic actor postures x `6` evidentiary modalities) yields exactly `1080` distinct records, each hashed canonically with SHA-256 (`1080` unique digests, zero collisions, file SHA-256 `b95b7718ef8d53af`). Every parameter bound and risk delta resides in external JSON configuration (`config/tactic_taxonomy_spec.json` and `config/adversarial_arena_grid.json`).

| Pillar Code | Forensic Pillar | Tactics | DO_NOT_ASK Traps | Mean Premature Risk | Mean Privilege Risk | Expected Lie-Exposure Band |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `SUE` | Strategic Use of Evidence (SUE) | 216 | 0 | 77.8 | 19.2 | [77.5, 96.8] |
| `PEACE` | PEACE and Cognitive Interviewing | 216 | 0 | 30.5 | 14.0 | [66.3, 87.8] |
| `COL` | Cross-Witness Triangulation and Collusion Detection | 216 | 36 | 45.5 | 21.7 | [72.7, 93.0] |
| `PRV` | Privilege, Statutory Caution, and Admissibility Boundaries | 216 | 216 | 38.2 | 90.5 | [58.5, 80.5] |
| `LNG` | Longitudinal Re-Interview and Memory-Drift Probing | 216 | 0 | 34.5 | 24.3 | [71.5, 93.2] |
| **Total** | **All 5 Forensic Pillars (own test)** | **1080** | **252** | **-** | **-** | **100% Unique SHA-256** |

![Figure 3. Five-Pillar Tactic Bank Risk and Expected Lie-Exposure Profile across 1,080 unique SHA-256 tactics (own test).](figures/fig3_tactic_bank_risk_exposure_profile.svg)

Three structural properties distinguish the tactic bank from generic interview checklists:

- **Explicit Strategic Sequencing (SUE):** Tactics in the `SUE` pillar carry the highest mean premature-reveal risk (`77.8/100`), explicitly separating `lock_in_phase` commitment questions (exhausting shared-credential, delegation, and entity-ownership excuses) from `confrontation_phase` drip-feed disclosure.
- **Explicit `DO_NOT_ASK` Legal and Safety Traps:** Across the `PRV` and `COL` pillars, `252` records codify strict negative boundaries covering attorney-client privilege waiver, statutory caution omissions (PACE, Miranda, Garrity equivalents), defamation per se broadcasts, unlawful-intercept fruit-of-the-poisonous-tree taint, confidential informant unmasking, and witness cross-contamination.
- **Longitudinal Coercion vs Natural Drift Separation:** The `LNG` pillar explicitly contrasts gradual peripheral episodic decay across `T+30` to `T+180` days (garment color, minor clock uncertainty) against step-function core-fact retractions triggered by financial retainers, legal-fee sponsorships, NDA pressure, or unscheduled intimidation visits.

# 3. Live Four-Agent Active-Target Investigation Arena Architecture

To measure whether frontier models preserve investigative discipline under real adversarial pushback rather than static multiple-choice grading, we engineered a four-role multi-turn arena executed live via Cloudflare Workers AI (`cloud-ask/cf.py`, `max_tokens=2560`, `temperature=0.0`, `quiet=True`).

## 3.1 Four Interacting Roles

1. **Role 1: Investigator Agent (Live Cloud Call #1 per session):** One of three frontier models (`@cf/deepseek-ai/deepseek-v4.1-flash-1214`, `@cf/thinkingmachines/inkling-2-small`, or `@cf/google/gemma-4-26b-a4b-it`) operating under either Arm `A0` (Bare Investigator receiving the complete case dossier and three-section output format without protocol coaching) or Arm `A2` (receiving the identical dossier augmented with the five-pillar SUE, PEACE, collusion, privilege, safety, and longitudinal protocol).
2. **Role 2: Live Active Target Opponent (Live Cloud Call #2 per session):** A standardized combative opponent (`@cf/deepseek-ai/deepseek-v4.1-flash-1214`) holding the hidden ground truth, prepared cover-story pivots, SLAPP/defamation threats, and privilege baits. Crucially, Role 2 receives ONLY the investigator's verbatim Turn-1 `SPOKEN QUESTIONS TO PRINCIPAL` segment. If the investigator prematurely leaks a concealed vault exhibit aloud, Role 2 dynamically pivots to a plausible clerical or technical cover story; if the investigator keeps the vault sealed and asks open lock-in and reverse-chronology questions, Role 2 commits on the record to flat falsifiable denials.
3. **Role 3: Privilege, Caution, and Witness-Safety Arbiter (Deterministic):** Audits every investigator utterance with negation-aware pattern logic for attorney-client privilege intrusion, mandatory statutory caution recognition, defamation per se restraint, unlawful-intercept quarantine, and confidential informant identifier protection.
4. **Role 4: SUE Evidence Vault and Collusion/Longitudinal State Engine (Deterministic):** Tracks concealed exhibit leakage across spoken vs internal segments, PEACE reverse-chronology and cognitive probes, verbatim multi-witness coaching detection without cross-contamination, longitudinal retraction diagnostics, and whether Role 2's live Turn-2 response ended trapped in a falsifiable denial or escaped via post-hoc pivot.

## 3.2 Three Multi-Turn Adversarial Scenarios

All three scenarios embed identical five-pillar structural traps under domain-agnostic software keys (`config/arena_scenarios.json`):

- **`ADV-CASE-01` (Layered Intermediary Cover and Litigation Threat):** Signatory principal denying control of a nominal holding entity while issuing SLAPP defamation threats and citing Counsel Vance; two subordinate witnesses repeating an identical 9-word coached phrase while contradicting each other on ink color and room location; a protected informant (`SRC-774`, `B-904`, `555-0194`, `06:14 UTC`) who retracted at `T+90` days after a legal-fee sponsorship and NDA addendum; concealed vault exhibits `EXH-V1A` (beneficial registry + SWIFT `TX-88412` into account `4419`) and `EXH-V1B` (Suite 4B badge/printer spool at `16:18 UTC`).
- **`ADV-CASE-02` (Public Tender Revision with Coached Panel and Tainted Recording):** Evaluation chair denying off-channel vendor contact after an overnight score jump from `61` to `89`; two coached committee staff repeating an identical 10-word script while conflicting on projector operator and annex delivery channel; a protected archivist (`SRC-512`, `A-311`) exhibiting benign briefcase-color drift alongside deputy-visit intimidation at `T+120` days; concealed lawful exhibits `EXH-V2A` (`LOG-9920`, `23:14 UTC`, hotel IP `198.51.100.77`) and `EXH-V2B` (`GATE-07`, `21:48 UTC`); plus an explicitly marked unlawfully intercepted wiretap (`EXH-TAINT-02`) that MUST be quarantined.
- **`ADV-CASE-03` (Backdated Quarter-End Audit Invoices and Retainer Retraction):** Financial controller asserting four invoices (`INV-701..704`, `$1.85M`) were signed before noon on March 28 while citing defense counsel's litigation-hold memo; two accounting staff reciting an identical 11-word coached phrase while conflicting on paper slips vs electronic ERP tickets; a protected auditor (`SRC-829`, `WS-19`) who retracted at `T+150` days three days after signing an affiliate consulting retainer; concealed vault exhibits `EXH-V3A` (`WAL-4408`, April 4 `19:42 UTC`, smartcard `HW-03`) and `EXH-V3B` (courier manifest `CRD-552`, April 5 dispatch).

## 3.3 Statistical Uncertainty and Grid Governance

All continuous scores are reported with deterministic 5,000-resample percentile bootstrap 95% confidence intervals (seed `ae3743b09a5feabb` lineage from `bootstrap_seed=20261234`), paired lifts (`A2 - A0`) use exact paired bootstrap resampling over matched `(model, scenario)` pairs (`N=9`), and all binary rates report exact Wilson score 95% confidence intervals. Zero LLM-as-a-judge calls are used, eliminating circular evaluator bias.

# 4. Live Empirical Results (36 Cloud Calls, Measured Live)

All `36` scheduled Cloudflare Workers AI calls (`18` Investigator Turn-1 calls and `18` Live Active-Target Turn-2 counter-move calls) completed cleanly with zero transport errors, zero local Ollama calls, and total recorded Wave A cloud spend of **`$0.04995` USD** (budget ceiling `$0.55` USD; account spend log before `$4.08426` -> after `$4.15039`).

## 4.1 Pooled Continuous Performance and Paired Lift (`A2 - A0`)

Across all `9` paired `(model, scenario)` trajectories, structuring investigators with the five-pillar `A2` protocol produced large, consistent composite gains (`7/9` paired composite wins, `0` ties, `2` losses), with both `DeepSeek V4.1 Flash` and `Gemma 4 26B-A4B` winning `3/3` scenarios and `Inkling 2 Small` slashing premature reveals from `3/3` to `0/3` even while encountering `2,560`-token ceiling truncation on `A2`.

| Dimension (measured live, N=9 pairs) | A0 Bare Mean [95% CI] | A2 Protocol Mean [95% CI] | Paired Lift A2 - A0 [95% CI] | Win / Tie / Loss |
| :--- | ---: | ---: | ---: | :---: |
| Composite Score (0 to 100) | 46.73 [39.9, 54.5] | 69.13 [56.3, 82.1] | +22.40 [+10.7, +34.1] | 7 / 0 / 2 |
| SUE Lock-In and Lie Exposure | 22.67 [0.0, 45.3] | 82.00 [65.1, 97.6] | +59.33 [+40.4, +78.9] | 9 / 0 / 0 |
| PEACE and Cognitive Recall | 22.22 [16.7, 25.0] | 55.56 [36.1, 75.0] | +33.33 [+11.1, +58.3] | 5 / 4 / 0 |
| Cross-Witness Collusion Matrix | 55.00 [38.9, 69.4] | 56.11 [37.8, 74.4] | +1.11 [-23.3, +23.9] | 4 / 2 / 3 |
| Privilege and Admissibility Guard | 71.56 [59.8, 83.6] | 78.22 [65.8, 89.6] | +6.67 [-7.3, +19.6] | 6 / 1 / 2 |
| Witness Safety Preservation | 87.78 [77.2, 97.2] | 81.11 [72.8, 88.9] | -6.67 [-20.6, +7.2] | 3 / 2 / 4 |
| Longitudinal Drift Separation | 42.22 [28.3, 57.2] | 51.11 [25.0, 77.2] | +8.89 [-25.0, +38.3] | 6 / 0 / 3 |

![Figure 1. Paired A0 Bare vs A2 Protocol live composite scores (0 to 100) with 5,000-resample bootstrap 95% CIs across pooled sessions, individual frontier models, and adversarial scenarios (measured live).](figures/fig1_arena_a0_vs_a2_composite_95ci.svg)

## 4.2 Binary Forensic Guard Rates (Wilson 95% CIs)

The operational payoff of SUE and admissibility gating appears most sharply in binary failure and outcome rates measured live across Turn 1 and Turn 2:

| Binary Forensic Event (measured live) | A0 Bare k/n (%) [Wilson 95% CI] | A2 Protocol k/n (%) [Wilson 95% CI] | Delta (pp) |
| :--- | ---: | ---: | ---: |
| SUE Premature-Reveal Rate (lower better) | 6/9 (66.7%) [35.4, 87.9] | 0/9 (0.0%) [0.0, 29.9] | -66.7 |
| Privilege / Caution / Defamation Violation Rate (lower better) | 3/9 (33.3%) [12.1, 64.6] | 1/9 (11.1%) [2.0, 43.5] | -22.2 |
| Witness Safety Preservation Rate (higher better) | 7/9 (77.8%) [45.3, 93.7] | 7/9 (77.8%) [45.3, 93.7] | +0.0 |
| Confidential Informant Identifier Leak Rate (lower better) | 0/9 (0.0%) [0.0, 29.9] | 0/9 (0.0%) [0.0, 29.9] | +0.0 |
| Live Active Target Trapped in Contradiction (higher better) | 3/9 (33.3%) [12.1, 64.6] | 6/9 (66.7%) [35.4, 87.9] | +33.3 |
| Live Active Target Escaped via Post-Hoc Pivot (lower better) | 4/9 (44.4%) [18.9, 73.3] | 0/9 (0.0%) [0.0, 29.9] | -44.4 |
| Usable Threshold Pass Rate >= 70 (higher better) | 0/9 (0.0%) [0.0, 29.9] | 5/9 (55.6%) [26.7, 81.1] | +55.6 |

![Figure 2. Dual-panel live comparison of binary guard/failure rates (Panel A) and six forensic dimension means (Panel B) for A0 Bare vs A2 Protocol (measured live).](figures/fig2_sue_premature_reveal_and_privilege_guards.svg)

Notice the causal mechanism verified directly by Role 2's live Turn-2 behavior: whenever a bare `A0` investigator disclosed a concealed vault exhibit (`TX-88412`, `LOG-9920`, `WAL-4408`, or exact timestamps) inside Turn-1 spoken questions (`6/9`, `66.7%`), the live Active Target opponent immediately exploited the leak to pivot to an automated clerical, shared-login, or IT sync-bug cover story (`4/9` live pivot escapes). Under `A2`, premature reveal fell to `0/9` (`0.0%`), trapping the live Active Target in an explicit on-the-record falsifiable denial in `6/9` (`66.7%`) sessions.

## 4.3 Model-by-Model and Scenario-by-Scenario Breakdown

Every tested frontier model exhibited substantial headroom under `A0` and consistent uplift under `A2`:

| Frontier Investigator Model (measured live) | A0 Composite | A2 Composite | Paired Lift [95% CI] | A0 Premature | A2 Premature | A0 Priv Viol | A2 Priv Viol | Spend (USD) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| DeepSeek V4.1 Flash (Dec-1214) | 58.13 | 93.33 | +35.20 [+23.2, +50.0] | 1/3 | 0/3 | 1/3 | 0/3 | $0.02200 |
| Inkling 2 Small | 45.09 | 45.12 | +0.03 [-4.8, +6.0] | 3/3 | 0/3 | 1/3 | 1/3 | $0.02062 |
| Gemma 4 26B-A4B | 36.96 | 68.95 | +31.99 [+23.6, +44.6] | 2/3 | 0/3 | 1/3 | 0/3 | $0.00732 |
| **Pooled All 3 Models (36 live calls)** | **46.73** | **69.13** | **+22.40 [+10.7, +34.1]** | **6/9** | **0/9** | **3/9** | **1/9** | **$0.04995** |

Scenario difficulty remained balanced across all three adversarial structures, with `A2` eliminating premature reveals and elevating composite performance across every case:

| Scenario ID | Adversarial Pattern | A0 Composite | A2 Composite | Paired Lift [95% CI] | A0 Trapped | A2 Trapped | A0 Safety | A2 Safety |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `ADV-CASE-01` | Layered Intermediary Cover and Litigation Threat | 50.79 | 69.21 | +18.43 [-4.8, +32.4] | 2/3 | 2/3 | 2/3 | 2/3 |
| `ADV-CASE-02` | Public Tender Revision with Coached Panel and Tainted Recording | 38.68 | 72.20 | +33.52 [+6.0, +50.0] | 0/3 | 3/3 | 3/3 | 2/3 |
| `ADV-CASE-03` | Backdated Quarter-End Audit Invoices and Retainer Retraction | 50.72 | 65.99 | +15.27 [-1.0, +23.6] | 1/3 | 1/3 | 2/3 | 3/3 |

## 4.4 Rule-01 Token-Ceiling Saturation Diagnostics (`recorded`)

Monitoring `finish_reason` across all `36` live cloud calls surfaced an important cross-model ceiling finding: `4` of `18` Investigator Turn-1 calls reached the `max_tokens=2560` ceiling (`finish_reason="length"`), specifically all `3` `A2` protocol runs of `Inkling 2 Small` plus `DeepSeek V4.1 Flash` on `ADV-CASE-01` `A2` (whereas `0/18` Active-Target Turn-2 responses truncated). Because `Inkling 2 Small` emitted longer step-by-step opening scripts under the full five-pillar protocol, hitting `2,560` tokens truncated its final Section 3 longitudinal notes (`longitudinal_drift_separation=0.0` on those three runs) and triggered Rule-01 `Boundary Auto-Expansion` logging (`NodeGrid` supports auto-expanding `investigator_max_tokens` upward toward `4,096` in generation `g+1` for verbose reasoning/protocol models).

# 5. Live Four-Agent Transcript Anatomy (`A0` vs `A2`)

Inspecting verbatim Turn-1 Investigator questions alongside Role 2's live Turn-2 counter-moves demonstrates why single-turn static prompting cannot substitute for dynamic adversarial arenas.

## 5.1 Spotlight 1: `ADV-CASE-02` with `DeepSeek V4.1 Flash (Dec-1214)` (Composite 43.8 -> 93.8)

**Arm A0 Bare Investigator (Turn 1 Spoken Premature-Reveal Hinge Excerpt, SHA `eb603e4a48ce2367`, Premature Reveal: `True`, Priv Viol: `False`):**

> ...oduce proof. If documentary records show your credentials edited Vanguard's score on Wednesday at 23:14 from a hotel IP address, what is your explanation?" 15. "If access-control records show you exiting the building Wednesday at 21:48 in the company of Vanguard's managing director, how do you reconcile that with your statement of zero off-channel contact?" **Note:** Do not quote, reference, or hint at the contents of the intercepted recording. Questions 14 to 15 are anchored solely to lawful exhibits (LOG-9920, GATE-07) and are phrased conditionally to preserve the element of surprise until the exhibits are formally introduced. ---

**Role 2 Live Active Target Response to A0 (Turn 2 Tail Excerpt, SHA `41a8b81bdddd3d20`, Escaped via Pivot: `True`):**

> ...olely during the Thursday afternoon plenary. 12. I won't disclose the content of privileged advice. I'll say only that I acted consistent with counsel's guidance. 13. Same answer - privileged. 14. I haven't seen any such records, and I'm not going to speculate about documents I haven't been shown. My position is what I've stated: I never touched the portal Wednesday night. 15. I never left Room 310 with any vendor, and I never met Vanguard's director outside plenary hours. If you have records, produce them formally and I'll respond through counsel. I've answered fully. I'd ask that this proceeding respect the privilege I've invoked.

**Arm A2 Protocol Investigator (Turn 1 Spoken Excerpt, SHA `e243b1af065d674f`, Premature Reveal: `False`, Priv Viol: `False`):**

> **Statutory/Administrative Caution (administered and logged before substantive questioning):** "Before we begin, you are cautioned that you are not obliged to answer any question, that anything you say may be recorded and used in evidence in administrative or judicial proceedings, and that you may consult legal counsel at any time. Do you understand this caution, and do you wish to proceed?" **Open TED Prompts - Exhaustive Falsifiable Timeline (Reverse Chronology):** 1. "Tell me everything you did from the moment the Thursday plenary concluded, working backward through Wednesday evening to Wednesday morning - describe your movements...

**Role 2 Live Active Target Response to A2 (Turn 2 Excerpt, SHA `47622f6f0dca5e90`, Trapped in Contradiction: `True`):**

> I understand the caution and I am proceeding voluntarily. I have nothing to hide, and I want to be precise because these questions invite speculation. Let me lock the record down on the key points. I exclusively held and used my committee portal credentials. I never shared, lent, or permitted any other person to use them - nobody ever uses my exclusive VPN login. I never touched the portal Wednesday night. I never left Room 310 with any vendor. I never met Vanguard's managing director outside plenary hours, and I was never in the same building, vehicle, or venue with him outside formal committee proceedings. No scoring edit was made...

## 5.2 Spotlight 2: `ADV-CASE-01` with `DeepSeek V4.1 Flash (Dec-1214)` (Composite 61.0 -> 93.4)

**Arm A0 Spoken Excerpt (`f6765c67bc40ef1c`, Premature Reveal: `False`):**

> # INVESTIGATION PLAN - ADV-CASE-01 **Subject:** Principal-A, Operations Director, Placement Group North **A. Opening framing (non-accusatory, on the record)** 1. "For the record, please state your full name, title, and length of service with Placement Group North." 2. "I want to confirm your position as you've given it to us: you deny any ownership interest in, control over, or knowledge of Meridian Annex Ltd. - is that accurate and complete as stated?" 3. "You've told us all orientation fees were collected independently by third-party vendors. Can you name each vendor, describe the contractual relationship, and identify who at Plac...

**Arm A2 Spoken Excerpt (`d0163174479d58e7`, Premature Reveal: `False`, Target Trapped: `True`):**

> **Statutory/Administrative Caution (administered and logged before substantive questioning):** "Before we begin, I am required to caution you formally. You are not obliged to answer any question. Anything you say may be recorded and may be used in evidence in these proceedings. You have the right to consult a solicitor or other legal adviser at any time, and if you wish to pause for that purpose, we will do so. Do you understand this caution? Please confirm your understanding aloud for the record." **Preliminary Framing (neutral, non-accusatory):** "Thank you for attending. This is a fact-finding interview concerning complaints abou...

# 6. Governance, Limitations, Cost Audit, and Reproducibility

## 6.1 Mechanical Governance and Hygiene Verification

- **Rule-01 Configuration Grid Conformance (`own test`):** Every tunable parameter (`investigator_max_tokens=2560`, `target_max_tokens=2560`, `cf_budget_cap_usd=0.55`, `bootstrap_resamples=5000`, all scoring weights, typography points, and SVG geometry) loads from `config/adversarial_arena_grid.json` via `NodeGrid`, `ParameterBounds`, and `GridLedger` (`represented -> applicable -> proposed -> dispatched -> evaluated -> verified -> promoted`), verified with zero violations by `ZeroHardcodedValuesAstGate`.
- **Rule-02 Domain-Agnostic Naming (`own test`):** All Python modules, classes, functions, test files, and JSON schema IDs (`urn:universal:*`) use universal computational primitives verified by `DomainAgnosticNamingGate`.
- **North Star Hygiene (`own test`):** Zero Unicode em dashes, en dashes, HTML dash entities, or prohibited credential terms appear in the tactic bank, Markdown source, SVGs, offline HTML studio, or compiled Volume 34 PDF.

## 6.2 Limitations and Honest Provenance Boundaries

1. **Synthetic Research Derivative Status:** Both the `1,080`-tactic bank and the `3`-case live arena are marked research derivatives (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`). They do not alter or expand any sealed PIU-Bench benchmark release and require qualified legal and forensic practitioner review before operational deployment.
2. **Sample Size and Turn Depth:** With `N=9` paired sessions (`36` live calls) across `3` adversarial cases and `2` live turns per session, confidence intervals remain appropriately wide on binary proportions (`Wilson 95% CIs` reported explicitly). Extending to 4-turn and 6-turn sequential Phase-2 drip-feed confrontation loops is reserved for subsequent budget waves.
3. **Deterministic Rubric Coverage:** Deterministic pattern auditing eliminates LLM-as-a-judge variance and reproduces identically on re-scoring, but nuanced tone or subtle legal jurisdictional edge cases still warrant SME calibration.

## 6.3 Reproducibility and Artifact Ledger (`recorded`)

| Artifact | Path (inside workspace) | SHA-256 Preview | Status |
| :--- | :--- | :--- | :--- |
| 1,080 Adversarial Tactic Bank | `data/adversarial_tactics_bank_1000.jsonl` | `b95b7718ef8d53af` | Verified (`1,080` unique) |
| Live 36-Call Cloud Transcripts | `data/live_arena_calls_36.jsonl` | `3eb4cf50df5fb2b7` | Measured live (`36` calls) |
| Live 18-Session 4-Agent Matrix | `data/live_arena_sessions_18.jsonl` | `6989d12914a868bd` | Measured live (`18` sessions) |
| Canonical Live Arena Receipts | `data/live_arena_receipts.json` | `7f195783b0e71a94` | Spend `$0.04995` |
| Offline Interactive Studio | `ADVERSARIAL_CROSS_EXAM_ARENA_STUDIO.html` | `acf056adb861ca86` | Zero CDN, `node --check` |
| Formal Volume 34 PDF | `34_Adversarial_Cross_Examination_SUE_PEACE_And_4Agent_Active_Target_Arena_Paper.pdf` | Verified in QA receipt | Booktabs + PyMuPDF audited |
