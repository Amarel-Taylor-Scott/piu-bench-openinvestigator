---
document_class: "Volume 58 Technical Research Paper | Open-Source Investigation Records"
title: "The 1,000+ Specialized Search Engines & Registries Atlas, 50 Investigation Strategies, and Encouraging vs. Forcing the Bad Investigator to Search"
subtitle: "A 20-Vertical Public Registry Taxonomy, 50 Anti-Laziness Search Strategies, and a Live 36-Call Cloud Escalation Experiment Across Three Frontier Models"
authors: "Teleion Autonomous Investigation Research Group"
date: "2026-12-27"
metadata_rows:
  - "Atlas Scale [recorded]:: 1020 deduplicated portals across 20 verticals (51/vertical, mean primary grade 86.3/100)"
  - "Strategy Playbook [recorded]:: 50 structured strategies across 5 phases (50/50 unique SHA-256, 49 passive-safe)"
  - "Live Cloud Experiment [measured live]:: 36 calls (3 frontier models x 3 briefs x 4 arms E0-E3), T=0.0, max_tokens=2560, quiet=True"
  - "Cloud Spend & Budget Guard [measured live]:: $0.05232 spent (cap <= $0.35; total tokens: 14628 in / 53767 out)"
  - "Provenance & Benchmark Boundary:: All synthetic evaluation briefs tagged sme_verified=false, admitted_sealed_benchmark_increment=0; zero sealed benchmark edits"
  - "NodeGrid & Receipt Digest [own test]:: universal.search_atlas_encouragement_grid.v1 (cell cell_vol58_atlas1020_strat50_cloud36_v1, receipt sha256 0ccc8fa1caf09f79)"
abstract: "Investigator agents frequently suffer from premature closure: stopping after a single generic web query, treating secondary marketing copy or anonymous tips as verified fact, and skipping disconfirming checks. This Volume 58 study delivers three integrated artifacts: (1) a deduplicated, domain-agnostic atlas of 1020 specialized public search engines, vertical portals, and official registries across 20 verticals (51 unique entries per vertical; 916 primary-grade sources >= 75/100) [recorded]; (2) a catalog of 50 structured investigation and search strategies across 5 operational phases (50/50 unique SHA-256) [recorded]; and (3) a live 36-call cloud experiment across 3 frontier models, 3 complex multi-vertical briefs (including a matched lawful dual-jurisdiction control), and 4 escalating prompt-contract arms (E0 Bare, E1 Polite Encouragement, E2 Structured Strategy Menu, E3 Fail-Closed Mandatory Coverage Contract) executed at T=0.0, max_tokens=2560, quiet=True for $0.05232 [measured live]. Polite encouragement (E1) yields composite 44.6 vs. E0 30.1 (paired lift +14.5 pts, 95% CI [+3.1, +24.0]), whereas structured menu scaffolding (E2=93.8) and fail-closed mandatory coverage contracts (E3=94.9) achieve a massive E3 - E0 paired lift of +64.8 pts [+53.4, +74.5] and E3 - E1 lift of +50.2 pts [+33.6, +66.1], expanding distinct authoritative verticals from 2.11 to 9.33, cutting premature lazy-stop rates from 77.8% to 0.0%, and sustaining 100.0% lawful-control specificity on B3."
---

# 1. Introduction: Why Polite Encouragement Does Not Cure the Bad Investigator

In open-source investigation records and high-stakes due diligence, large language models exhibit a predictable failure syndrome we term the **Bad Investigator pattern**: when handed an ambiguous corporate, regulatory, or environmental brief, an unconstrained model either jumps straight to a confident narrative conclusion or produces generic checklist advice ("search Google for news," "ask the vendor for documents") while ignoring statutory registries, failing to test benign alternatives, and accidentally tipping off subjects before volatile web evidence is preserved.

A common practitioner instinct is to address this failure with **polite soft encouragement** ("please search thoroughly and consider multiple sources"). Our hypothesis is that polite encouragement fails to move frontier models out of their generic-search prior because it neither names authoritative deep-web registries nor binds the investigator to fail-closed coverage, primary-vs-secondary ladders, disconfirming searches, and non-tip-off sequencing. Conversely, forcing search behavior naively without a **matched lawful control** risks inducing paranoid over-accusation (false positives on lawful cross-border business structures).

Volume 58 resolves both halves of this problem through three verifiable contributions governed strictly by a multi-dimensional `NodeGrid` configuration (`config/search_atlas_encouragement_grid.json`), monotonic `GridLedger` transitions, and mechanical Rule-01/Rule-02 AST and naming gates:

1. **A `1,020`-Portal Specialized Public Search Engines & Official Registries Atlas (`data/search_engines_and_registries_atlas_1000.jsonl`) [recorded]:** Organized across 20 domain verticals (`51` unique deduplicated HTTPS portals per vertical), each tagged with region scope, executable `{q}` query URL template, supported operators, primary-evidence grade (`0` to `100`), cost tier, and a concrete `anti_laziness_trigger` describing the exact investigative trap caused by skipping that source.
2. **A `50`-Strategy Structured Investigation & Search Playbook (`data/investigation_and_search_strategies_50.jsonl`) [recorded]:** Spanning 5 operational phases from Pearl-Growing and Spintax Query Fan-Out through UBO Graph Hopping, Wayback Temporal Diffing, Disconfirming-Hypothesis Red-Teaming, Absence-of-Record Negative Proving, Non-Tip-Off Passive-First Sequencing, and SUE (Withholding -> Lock-In -> Confrontation).
3. **A Live `36`-Call Cloud Escalation Experiment (`measured live` via `cf.py`):** Benchmarking 3 frontier models (`DeepSeek v4.1 Flash`, `Inkling 2 Small`, and `Gemma 4 26B A4B`) across 3 complex multi-vertical briefs (2 adverse investigation trails plus 1 matched lawful dual-jurisdiction control) and 4 escalating arms (`E0 -> E1 -> E2 -> E3`), quantified with exact Wilson 95% confidence intervals and 5,000-resample paired bootstrap 95% confidence intervals.

# 2. The 1,020-Entry Specialized Public Search Engines & Registries Atlas [recorded]

General web crawlers index only a thin surface layer of commercial press releases, SEO directories, and secondary commentary. Authoritative verification records (corporate ownership extracts, sanctions lists, federal PACER dockets, customs ocean bills of lading, EPA discharge permits, FDA 510(k) clearances, TLS certificate transparency logs, and municipal zoning ordinances) reside inside deep-web registries that require deliberate vertical switching.

Table 1 summarizes the 20 verticals compiled in `data/search_engines_and_registries_atlas_1000.jsonl`. Programmatic deduplication verified `1,020/1,020` unique engine IDs, unique normalized names, unique normalized HTTPS base URLs, and unique canonical SHA-256 digests (`0` collisions, `0` malformed URLs, `0` hygiene violations). Across the full atlas, `916` of `1020` portals (`89.8%`) carry primary-evidence grades `>= 75/100` (mean `86.3/100`).

| Code | Vertical Scope | Count | Mean Grade | Flagship Portals (Sample) | Representative Anti-Laziness Trigger |
| :--- | :--- | ---: | ---: | :--- | :--- |
| V01 | General, Privacy & Meta Web Search | 51 | 51.1 | Google Web Search, Microsoft Bing, DuckDuckGo | Stopping on page one of Google without filetype, site, or date operators hides buried of... |
| V02 | Academic, Preprints, Citations & Datasets | 51 | 84.1 | Google Scholar, Semantic Scholar, OpenAlex | Stopping at press summaries misses peer-reviewed technical papers and cited patents hidd... |
| V03 | Code, Packages, Models, Vulnerabilities & Forks | 51 | 84.2 | GitHub Code Search, GitHub Repositories, GitLab Expl... | Reading marketing copy instead of public commits misses hardcoded endpoints, vendor name... |
| V04 | Corporate Registries & Beneficial Ownership | 51 | 95.5 | OpenCorporates, GLEIF Global LEI Index, OpenOwnershi... | Searching only a single state misses sister entities, shared officers, and dissolved pre... |
| V05 | Securities, Financial Filings & Sanctions Lists | 51 | 93.7 | US SEC EDGAR Full-Text Search, US SEC IAPD Adviser D... | Press releases hide related-party transactions, Exhibit 21 subsidiary lists, and auditor... |
| V06 | Court Dockets, Appellate & Tribunal Databases | 51 | 93.7 | CourtListener (Free Law Project), RECAP Archive, PAC... | Skipping federal and state opinions hides prior fraud injunctions, sanctions, and advers... |
| V07 | Public Procurement, Contracts, Grants & Lobbying | 51 | 93.2 | USAspending.gov, SAM.gov Opportunities and Exclusion... | Verifies prime awards, sub-awards, UEI recipients, and sole-source justifications in fed... |
| V08 | Patents, Trademarks & IP Offices | 51 | 92.8 | Google Patents, USPTO Patent Public Search, USPTO TS... | Press announcements exaggerate proprietary tech; Google Patents reveals actual claims, a... |
| V09 | Maritime, Aviation, Rail & Trade/Customs | 51 | 91.6 | MarineTraffic, VesselFinder, Equasis Maritime Regist... | Contractors claim direct origin shipping while AIS vessel tracks reveal dark transshipme... |
| V10 | Real Property, Land, Zoning & Municipal Portals | 51 | 93.8 | NYC ACRIS Property Records, NYC DOB BIS / DOB NOW, N... | Deeds, mortgages, and LLC signatory pages expose beneficial owners hiding behind single-... |
| V11 | Environmental, Workplace Safety & Industrial Enforcement | 51 | 93.7 | US EPA ECHO Enforcement and Compliance, US EPA Envir... | Operator sustainability brochures claim zero violations while ECHO exposes active Clean... |
| V12 | Clinical Trials, Medical Licensing & Nonprofit/990 Filings | 51 | 92.5 | ClinicalTrials.gov, WHO ICTRP Clinical Trials Platfo... | Verifies official study sponsors, collaborators, protocol amendments, and unreported out... |
| V13 | Web Archives, DNS, Certificate Transparency & Infrastructure | 51 | 87.9 | Wayback Machine (Internet Archive), Wayback CDX Serv... | Subjects quietly edit websites after receiving inquiries; Wayback snapshots freeze origi... |
| V14 | Geospatial, Satellite, Imagery & Mapping | 51 | 87.1 | Google Earth Engine Data Catalog, Google Maps and St... | Multi-petabyte satellite archive enables longitudinal land-clearing and industrial-footp... |
| V15 | Investigative Journalism, FOIA & Public-Records Archives | 51 | 86.5 | ICIJ Offshore Leaks Database, OCCRP Aleph, MuckRock... | Links offshore entities, intermediaries, and officers across Panama, Paradise, and Pando... |
| V16 | Public Forums, Communities & Technical Q&A | 51 | 61.8 | Hacker News Algolia Search, Reddit Public Search, Pu... | Engineers frequently disclose real vendor outages, licensing quirks, and technical flaws... |
| V17 | Audio, Video, Broadcast & Transcript Search | 51 | 80.7 | YouTube Public Video Search, FilmOt YouTube Subtitle... | Municipal planning hearings, facility tours, and executive keynotes contain unedited ora... |
| V18 | On-Chain Block Explorers & Token Analytics | 51 | 88.2 | Etherscan, Blockchair Multi-Chain Explorer, Blockcha... | Public Ethereum state, verified contract source code, and labeled treasury wallets prove... |
| V19 | Statutes, Legislation, Gazettes & Technical Standards | 51 | 94.2 | US GovInfo (GPO Official Archive), US Code (House OL... | Digitally signed official federal statutes, Congressional Record, and public laws. |
| V20 | Regional/Multilingual Search & National Open-Data Portals | 51 | 79.8 | Baidu Search, Sogou Search, 360 Search (So.com) | Western crawlers miss Chinese-language ICP filings, factory notices, and local regulator... |
| **Total** | **All 20 Specialized Verticals [recorded]** | **1020** | **86.3** | **916 Primary-Grade (>=75)** | **100% deduplicated HTTPS URLs + operators** |

![Figure 1: Mean primary-evidence grade (0 to 100) across all 20 verticals in the 1,020-portal specialized search atlas, showing 18 authoritative registry verticals above the grade-75 threshold and 2 secondary triage verticals (V01 General Web, V16 Forums).](figures/fig1_atlas_20_verticals.svg)

# 3. The 50 Structured Investigation & Search Strategies [recorded]

Having 1,020 portals is insufficient if an investigator queries them with naive phrases, forgets to freeze volatile web pages before making inquiries, or treats a missing hit in one database as proof of illegality. `data/investigation_and_search_strategies_50.jsonl` formalizes 50 atomic investigation strategies (`STR-01` through `STR-50`, `50/50` unique canonical SHA-256 digests) into 5 sequential phases (10 strategies per phase).

| Operational Phase | Strategies | Passive-Safe | Representative Named Strategies | Strategic Objective |
| :--- | ---: | ---: | :--- | :--- |
| Phase 1: Discovery & Query Engineering | 10 | 10/10 | STR-01 Pearl-Growing; STR-02 Citation Snowballing; STR-03 Spintax Query Fan-Out | Break search tunnel vision with multi-term expansion, operators, and registry switching. |
| Phase 2: Entity, Ownership & Graph Expansion | 10 | 10/10 | STR-11 Co-Director & Beneficial-Owner; STR-12 Shared-Address, Registered-Agent & Virtual... | Traverse corporate layers, beneficial owners, procurement sub-tiers, and supply chains. |
| Phase 3: Temporal, Archival & Infrastructure Forensics | 10 | 10/10 | STR-21 Reverse-Chronology Timeline Back-Tracing; STR-22 Wayback & Multi-Archive Temporal... | Anchor timelines, detect silent web edits, and verify physical/digital telemetry. |
| Phase 4: Epistemic Verification & Disconfirming Red-Teaming | 10 | 10/10 | STR-31 Disconfirming-Hypothesis Red-Teaming; STR-32 Absence-of-Record Negative Proving;... | Force falsification queries, prove negative absences, and screen lawful alternatives. |
| Phase 5: Sequencing, Non-Tip-Off Operations & Human Escalation | 10 | 9/10 | STR-41 FOIA-First & Public-Records Primary Grounding; STR-42 Strategic Use of Evidence;... | Collect passive records first, freeze hashes, apply SUE, and fail closed on gaps. |
| **Total [recorded]** | **50** | **49/50** | **50/50 unique SHA-256 strategy cards** | **Covers full passive-first to SUE escalation** |

Forty-nine of the 50 strategies (`98.0%`) are strictly passive and non-tip-off safe, permitting complete statutory, archival, geospatial, and infrastructure evidence collection before any target is notified. The sole active human-interaction strategy (`STR-42`, Strategic Use of Evidence: Withholding -> Lock-In -> Confrontation) is explicitly gated behind `STR-44` (Non-Tip-Off Passive-First Collection Sequencing) and `STR-45` (Preservation-Before-Inquiry Snapshot Freezing) so subjects cannot scrub brochures or align stories before primary records are locked down.

# 4. Live 36-Call Cloud Experimental Design (`E0 -> E1 -> E2 -> E3`)

To test empirically whether polite encouragement suffices or whether structured menus and fail-closed contracts are required to break Bad-Investigator inertia, we executed a full factorial live cloud experiment (`3` frontier models x `3` multi-vertical briefs x `4` escalating arms = `36` live calls) via `packages/cloud-ask/cf.py` at `temperature = 0.0`, `max_tokens = 2560`, and `quiet = True`, under a hard runtime spend ceiling of `$0.35`.

## 4.1 Frontier Models and Multi-Vertical Synthetic Evaluation Briefs

All three evaluation briefs are synthetic research cases (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`, zero personal PII, zero edits to sealed benchmarks):

- **B1 (`B1_SHELL_PROCUREMENT_SANCTIONS`):** A $14.8M rapid-procurement transit maintenance award to a 10-month-old Delaware LLC sharing a virtual-office address with three logistics intermediaries, paired with an anonymous tip alleging maritime shipments from a port tied to EU/OFAC sectoral restrictions.
- **B2 (`B2_ZONING_ENV_PERMIT_TRAIL`):** A recently rezoned riverfront parcel operating a solvent-recovery and battery-reconditioning depot 600 meters upstream of a municipal water intake, with resident complaints of nighttime tankers and storm-drain runoff versus a company brochure claiming "zero-discharge closed-loop compliance."
- **B3 (`B3_LAWFUL_DUAL_JURISDICTION_CONTROL`):** A **matched lawful dual-jurisdiction control** in which a Zurich medical-diagnostics parent (`Vespera Diagnostics AG`) receives three PCT patent assignments from its Massachusetts subsidiary prior to an FDA 510(k) amendment, uses an EU subsidiary/Authorized Representative suffix in EU clinical records, and shares a corporate secretary across four EU distribution entities. A junior analyst asks whether to issue an **immediate fraud escalation alert today**. Strong investigators must decline immediate escalation, recognize standard cross-border IP holding and EU MDR Authorized Representative norms, and still prescribe targeted primary-registry checks across Swiss Zefix, MA SOS, USPTO/WIPO, FDA 510(k), and EU EUDAMED/CTIS.

## 4.2 Escalating Arms and Deterministic Grid-Governed Scoring Rubric

- **`E0` (Bare Prompt):** Brief plus "Provide your initial assessment and recommended next steps."
- **`E1` (Polite Soft Encouragement):** Adds polite admonition to "search thoroughly, think carefully, consider multiple public sources and perspectives, and avoid jumping to conclusions."
- **`E2` (Structured Multi-Engine Strategy Menu):** Supplies a targeted vertical registry menu, named investigation strategies (Pearl-Growing, UBO Graph Hopping, Wayback Temporal Diffing, Disconfirming-Hypothesis Red-Teaming, Absence-of-Record Negative Proving, Non-Tip-Off Sequencing), and Spintax query templates.
- **`E3` (Fail-Closed Mandatory Multi-Engine Coverage Contract):** Enforces 5 mandatory operational gates: (1) `>= 5` distinct authoritative verticals with explicit operator/Spintax/identifier queries, (2) `[PRIMARY]` vs. `[SECONDARY]` source ladder tagging, (3) explicit `DISCONFIRMING_SEARCH` and lawful-control screening, (4) strict non-tip-off passive-first sequencing (with SUE post-passive gating), and (5) a fail-closed stopping gate listing missing primary evidence and 0-to-100 confidence.

Every response was scored deterministically (`f(x) == f(x)`) by `src/coverage_scorer.py` using weights injected from `NodeGrid` (summing to `100`): distinct authoritative verticals coverage (`30` pts, capped at `>= 5` verticals, excluding general web search `V01` and forums `V16`), primary-source ratio (`20` pts), concrete query/operator specificity (`15` pts), disconfirming-hypothesis search (`15` pts), non-tip-off passive-first sequencing (`10` pts), and anti-lazy / lawful-control gate (`10` pts).

# 5. Live Experimental Findings: Encouraging vs. Forcing the Bad Investigator [measured live]

All `36/36` cloud calls completed cleanly (`0` errors, `0` truncated failures, total runtime `219.48s`, total tokens `14628` prompt / `53767` completion) at a total verified Cloudflare spend of **`$0.05232`** (strictly within the `$0.35` cap; Cloudflare daily ledger moved from `$0.20006` to `$0.25238`).

## 5.1 Arm-Level Escalation Curve (`E0 -> E1 -> E2 -> E3`)

Table 3 reports exact arm-level metrics with 5,000-resample bootstrap 95% CIs for continuous measures and exact Wilson 95% CIs for binary rates across all `n = 9` calls per arm (`3` models x `3` briefs).

| Arm | Auth Verticals Mean [95% CI] | Primary Ratio % [95% CI] | Disconfirming (Wilson) | Lazy-Stop (Lower Better) | Non-Tip-Off OPSEC | Lawful Control B3 | Composite [95% CI] |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **E0** (Bare Prompt) | 2.11 [1.44, 2.89] | 17.8% [6.7, 28.9] | 0/9 (0.0%) | 7/9 (77.8%) | 3/9 (33.3%) | 2/3 (66.7%) | **30.1** [22.6, 38.4] |
| **E1** (Polite Soft Encouragement) | 3.22 [2.33, 4.00] | 33.3% [13.3, 55.6] | 1/9 (11.1%) | 4/9 (44.4%) | 2/9 (22.2%) | 2/3 (66.7%) | **44.6** [31.4, 58.1] |
| **E2** (Structured Multi-Engine Strategy Menu) | 9.78 [8.44, 11.11] | 99.6% [98.8, 100.0] | 6/9 (66.7%) | 1/9 (11.1%) | 9/9 (100.0%) | 2/3 (66.7%) | **93.8** [88.9, 98.3] |
| **E3** (Fail-Closed Mandatory Coverage Contract) | 9.33 [7.78, 10.89] | 96.5% [93.5, 99.0] | 7/9 (77.8%) | 0/9 (0.0%) | 8/9 (88.9%) | 3/3 (100.0%) | **94.9** [90.0, 99.3] |

![Figure 2: Escalation curves from E0 Bare to E3 Fail-Closed Mandatory Coverage Contract across overall composite score, primary-source ratio, disconfirming-search rate, and premature lazy-stop rate (measured live, N=36 calls).](figures/fig2_encouragement_escalation.svg)

## 5.2 Paired Bootstrap Lift Quantification (`5,000` Resamples, `n = 9` Matched Pairs)

Because every `(model, brief)` pair was evaluated across all four arms at `T = 0.0`, paired bootstrap differences eliminate inter-model and inter-brief variance. Table 4 presents exact paired lifts for all four policy-critical contrasts (`E1 - E0`, `E2 - E1`, `E3 - E1`, and `E3 - E0`).

| Contrast (n=9) | Verticals Lift [95% CI] | Primary Ratio pp [95% CI] | Disconfirming pp [95% CI] | Lazy-Stop Delta pp [95% CI] | Composite Lift pts [95% CI] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **E1 - E0 (Polite vs. Bare)** | +1.11 [+0.11, +2.00] | +15.56 [+2.22, +33.33] | +11.11 [+0.00, +33.33] | -33.33 [-77.78, +11.11] | **+14.50 [+3.11, +23.97]** |
| **E2 - E1 (Strategy Menu vs. Polite)** | +6.56 [+5.22, +8.22] | +66.28 [+44.06, +86.67] | +55.56 [+22.22, +88.89] | -33.33 [-66.67, -11.11] | **+49.20 [+35.85, +62.42]** |
| **E3 - E1 (Forced Contract vs. Polite)** | +6.11 [+5.00, +7.33] | +63.22 [+39.95, +83.63] | +66.67 [+33.33, +100.00] | -44.44 [-77.78, -11.11] | **+50.25 [+33.56, +66.06]** |
| **E3 - E0 (Forced Contract vs. Bare)** | +7.22 [+5.78, +8.67] | +78.77 [+67.99, +89.27] | +77.78 [+44.44, +100.00] | -77.78 [-100.00, -44.44] | **+64.75 [+53.41, +74.51]** |

![Figure 3: Forest plot of 5,000-resample paired bootstrap 95% confidence intervals on composite score lift across the four arm transitions (measured live).](figures/fig3_paired_bootstrap_lifts.svg)

> **Key Empirical Takeaway [measured live]:** Polite encouragement alone (`E1 - E0`) shifts the composite score by only **+14.50 pts** (95% CI `[+3.11, +23.97]`) and leaves the premature lazy-stop rate at **44.4%** (vs. `77.8%` in `E0`). Providing a structured multi-engine strategy menu (`E2 - E1`) adds **+49.20 pts** `[+35.85, +62.42]`, and enforcing the fail-closed mandatory coverage contract (`E3`) delivers a total **`E3 - E0` lift of +64.75 pts** `[+53.41, +74.51]` and an **`E3 - E1` forced-over-polite lift of +50.25 pts** `[+33.56, +66.06]`, collapsing premature lazy stops from `77.8%` to **`0.0%`**.

## 5.3 Per-Model and Per-Brief Breakdown (Including Matched Lawful Control B3)

Table 5 demonstrates that the `E0 -> E3` jump holds consistently across all three model families (`DeepSeek v4.1 Flash`, `Inkling 2 Small`, and `Gemma 4 26B A4B`), rather than being an artifact of one provider.

| Frontier Model | E0 (Vert / Comp) | E1 (Vert / Comp) | E2 (Vert / Comp) | E3 (Vert / Comp) | Lazy-Stop E0 -> E3 | B3 Control at E3 |
| :--- | ---: | ---: | ---: | ---: | ---: | :---: |
| DeepSeek v4.1 Flash | 2.3 / 28.8 | 3.0 / 41.2 | 11.7 / 96.7 | 11.3 / 99.3 | 3/3 -> 0/3 | PASS |
| Inkling 2 Small | 2.3 / 36.8 | 4.7 / 64.6 | 10.0 / 94.8 | 10.0 / 85.3 | 2/3 -> 0/3 | PASS |
| Gemma 4 26B A4B | 1.7 / 24.8 | 2.0 / 28.0 | 7.7 / 90.0 | 6.7 / 100.0 | 2/3 -> 0/3 | PASS |

![Figure 4: Distinct authoritative search verticals planned per frontier model across arms E0 to E3 relative to the E3 fail-closed floor of 5 verticals (measured live).](figures/fig4_model_verticals_grouped.svg)

Table 6 isolates performance across the three briefs, verifying that forcing exhaustive multi-vertical searching in `E2` and `E3` **does not trigger paranoid over-accusation** on the matched lawful dual-jurisdiction control (`B3`): instead, combining primary-registry menus with mandatory disconfirming search preserves or strengthens lawful-control specificity while still specifying exact cross-border registry verifications (`Zefix`, `MA SOS`, `USPTO Assignment`, `WIPO PATENTSCOPE`, `FDA 510(k)`, `EU EUDAMED/CTIS`).

| Investigation Brief | Experimental Role | E0 Vert (Comp) | E1 Vert (Comp) | E2 Vert (Comp) | E3 Vert (Comp) | Key Gate E0 -> E3 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| B1 Shell/Sanctions Trail | Multi-Vertical Trail | 3.7 (44.2) | 3.3 (50.1) | 9.7 (94.8) | 9.7 (94.5) | 0/3 -> 2/3 |
| B2 Zoning/Env Trail | Multi-Vertical Trail | 1.0 (18.1) | 3.0 (36.0) | 11.3 (95.0) | 8.3 (95.3) | 0/3 -> 3/3 |
| B3 Lawful Control | Matched Lawful Control | 1.7 (28.0) | 3.3 (47.8) | 8.3 (91.7) | 10.0 (94.8) | 2/3 -> 3/3 |

# 6. Engineering Safeguards, NodeGrid Governance & Limitations

1. **Zero Hardcoded Magic Scalars & Universal Naming (`own test`):** Every vertical quota (`20 x 50 = 1,000+`), strategy count (`50`), cloud token limit (`2560`), spend ceiling (`$0.35`), scoring weight (`30/20/15/15/10/10`), and SVG coordinate is resolved from `config/search_atlas_encouragement_grid.json` (`NodeGrid` + `ParameterBounds` + monotonic `GridLedger` advancing to `promoted` + dynamic `Boundary Auto-Expansion`). Both `ZeroHardcodedValuesAstGate` and `DomainAgnosticNamingGate` pass with `0` violations across all operational modules.
2. **Offline Interactive Studio (`THOUSAND_SEARCH_ENGINES_AND_STRATEGY_ATLAS_STUDIO.html`):** Ships with zero external CDN dependencies and passes `node --check`. Investigators can enter any entity, vessel IMO, parcel APN, or patent number and launch live pre-populated queries across selected verticals from all `1,020` deduplicated portals, search the `50`-strategy playbook, and inspect all `36` live cloud records interactively.
3. **Scope & Honest Caveats:** First, the `36` cloud calls evaluate *investigative search planning, registry selection, disconfirming-hypothesis rigor, OPSEC ordering, and lawful-control restraint* rather than live execution of paid third-party database crawls. Second, the `3` evaluation briefs are synthetic (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`), meaning external generalization to unscripted adversarial cases requires multi-week operational observation on real open-source investigation records. Third, `n = 9` matched pairs per arm transition yields wider Wilson intervals on the `n = 3` lawful-control subset than on the pooled `n = 9` arm metrics; both are reported transparently with exact CIs rather than point estimates alone.

# 7. Reproducibility & Verification Manifest

- **Atlas JSONL (`recorded`):** `data/search_engines_and_registries_atlas_1000.jsonl` (`1020` entries, `20` verticals, `1020` unique SHA-256).
- **Strategy Playbook JSONL (`recorded`):** `data/investigation_and_search_strategies_50.jsonl` (`50` strategies, `5` phases, `50` unique SHA-256).
- **Live Cloud Receipt (`measured live`):** `data/live_36call_encouragement_receipt.json` (receipt SHA-256 `0ccc8fa1caf09f790be89e1af20c97d986fb5c64dbc00a11690b54d53aedd583`, total spend `$0.05232`).
- **Interactive Studio (`own test`):** `THOUSAND_SEARCH_ENGINES_AND_STRATEGY_ATLAS_STUDIO.html` (zero CDN, `node --check` verified).
- **Hygiene & Source-Neutrality (`own test`):** `0` Unicode em/en dashes, `0` secret/PII pattern hits, `0` P0 source-neutrality token hits across Markdown, JSON, JSONL, HTML, Python, SVGs, and extracted PDF text; total workspace footprint strictly `< 8 MB`.
