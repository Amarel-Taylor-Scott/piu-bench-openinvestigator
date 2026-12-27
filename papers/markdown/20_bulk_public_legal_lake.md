# Bulk Public-Domain Legal Transcript, Criminal, Civil, Discovery, and Interrogatory Data Lake

*Architecture, Cryptographic Provenance, Searchable FTS5 Indexing, and Statistical Forensic Profiling Across Hundreds of Thousands of Sanctioned Open-Access Records*

**Authors:** Teleion Forensic Corpus Engineering & Empirical Verification Program | **Date:** 2026-12-26

## 1. Mission Scope, Offload Storage Isolation, and System Architecture

Small anecdotal corpora of eight to ten transcripts cannot support statistically defensible evaluations of investigative reasoning, cross-examination tracking, or discovery-dispute analysis. Following the 2026-12-26 direct owner mandate to build a genuine high-volume open-access repository covering criminal trials, civil litigation filings, sworn depositions, congressional hearings, police testimony, discovery motions, and civil interrogatories, we engineered and executed an autonomous, disk-guarded bulk harvesting and SQLite FTS5 indexing pipeline.

Every raw Parquet, compressed JSONL.XZ, compressed JSONL.GZ, tokenizer cache, temporary staging artifact, mined pack, and SQLite FTS5 catalog file is physically confined to the ext4 offload mount (offload://public_forensic_legal_lake_2026/). Before every shard transfer and indexing phase, the DiskBudgetGuard checks both mounts via shutil.disk_usage and halts immediately if root NVMe free capacity drops below the 24.00 GiB floor, if offload free capacity drops below the 90.00 GiB floor, or if total compressed raw volume exceeds the 18.00 GiB ceiling. Zero bulk bytes are written to root NVMe, zero local Ollama inference is used, zero paywall or CAPTCHA bypasses occur, and total cloud language model spend is $0.00.

All operational parameters, disk safety ceilings, regex profile payloads, statistical estimator settings, and publication layout dimensions are externalized into a multi-dimensional NodeGrid (config/lake_grid.json) paired with a declarative profile payload (config/corpus_profiles.json). Mechanical pytest conformance gates verify zero unauthorized hardcoded numeric literals in Python source modules (ZeroHardcodedValuesAstGate) and zero domain-coupled module, class, function, or schema identifiers (DomainAgnosticNamingGate).

Across all **23** cryptographically verified shards harvested from **8** distinct open-access repositories, the pipeline scanned **455,301** gross records, filtered **644** ultra-short stubs and **3,387** cross-shard duplicates, and indexed **451,270** unique full-text public records totaling **993,123,749** words (mean 2,177.5 words/document, bootstrap 95% CI [2,134.3, 2,216.7], median 739.0). Multi-profile co-occurrence (records matching two or more distinct forensic genres simultaneously) reaches **154,478** records (34.23%, Wilson 95% CI [34.09%, 34.37%]; mean 1.197 matched profiles/record, bootstrap 95% CI [1.185, 1.207]).

## 2. Sanctioned Open-Access Bulk Sources and Cryptographic Provenance

All shards were harvested directly via HTTPS from unauthenticated, non-gated public HuggingFace dataset repositories representing public-domain court filings, historical criminal trial proceedings, U.S. Supreme Court and appellate oral arguments, congressional investigative hearings, Office of Inspector General reports, and open judicial opinions. Each downloaded shard was streamed atomically to a temporary part file on the offload volume while computing a streaming SHA-256 digest and verifying exact Content-Length integrity prior to rename.

Table 1: Verified Open-Access Bulk Repositories, Document Counts, Shares (Wilson 95% CI), and Word-Length Bootstrap Intervals.

| Source Repository | Shards | Raw MiB | Unique Records | Share % (Wilson 95% CI) | Mean Words (Boot 95% CI) |
|---|---:|---:|---:|---:|---:|
| Old Bailey Criminal Trial Proceedings (1674-1913) | 6 | 521.5 | 197,742 | 43.82% [43.67, 43.96] | 630.4 [611.5, 648.3] |
| ALEA KL3M U.S. Federal District PACER Filings (RECAP, N.D. Cal., C.D. Cal., D. Del., S.D. Fla.) | 5 | 403.8 | 94,093 | 20.85% [20.73, 20.97] | 1,048.2 [1,033.6, 1,063.0] |
| Free Law Project U.S. Appellate Oral Arguments | 5 | 1,051.5 | 73,482 | 16.28% [16.18, 16.39] | 5,382.2 [5,355.5, 5,411.3] |
| CourtListener Public-Domain U.S. Judicial Opinions | 1 | 299.2 | 58,239 | 12.91% [12.81, 13.00] | 2,767.5 [2,732.2, 2,806.2] |
| U.S. Supreme Court Oral Argument Transcripts (Pile of Law & Oyez) | 3 | 145.0 | 9,682 | 2.15% [2.10, 2.19] | 10,114.6 [10,043.7, 10,180.1] |
| U.S. Office of Inspector General Investigative Reports | 1 | 80.0 | 8,900 | 1.97% [1.93, 2.01] | 7,306.1 [6,456.1, 8,727.3] |
| U.S. NLRB Administrative Hearing Decisions & Witness Testimony | 1 | 55.8 | 7,670 | 1.70% [1.66, 1.74] | 5,372.2 [5,235.4, 5,519.6] |
| U.S. Congressional Committee Hearings (Aggregated Hearing Transcripts) | 1 | 39.5 | 1,462 | 0.32% [0.31, 0.34] | 3,091.8 [2,744.4, 3,558.9] |
| **Total Verified Lake** | **23** | **2,596.2** | **451,270** | **100.00%** | **2,177.5 [2,134.3, 2,216.7]** |

![Figure 1: Verified Unique Records by Open-Access Source Repository](research-workspace/bulk-legal-transcript-lake-v1/figures/fig1_corpus_composition.svg)

### Cryptographic Shard Manifest Audit

Manifest root digest `e10b9c7ce012078aa4c1da59695d386ebd790a269bd12db0ca03d5ac9aadae2e` binds all 23 downloaded shards plus the KL3M tokenizer asset (`9df7c7431fafda46`). Table 1b lists exact per-shard byte sizes and SHA-256 prefixes verified on disk.

| Shard ID | Source Slug | Format | Size (MiB) | SHA-256 Prefix | Status |
|---|---|---|---:|---|---|
| `obo_trials_00` | `old_bailey_criminal_trials` | `parquet` | 55.07 | `2eedca50e5277bb6` | verified |
| `obo_trials_01` | `old_bailey_criminal_trials` | `parquet` | 97.74 | `562f7c30dceb588b` | verified |
| `obo_trials_02` | `old_bailey_criminal_trials` | `parquet` | 69.60 | `0e3bb17e70fd12e1` | verified |
| `obo_trials_03` | `old_bailey_criminal_trials` | `parquet` | 71.43 | `c1dbc263b826b35f` | verified |
| `obo_trials_04` | `old_bailey_criminal_trials` | `parquet` | 100.42 | `9250a50e11396a8c` | verified |
| `obo_trials_05` | `old_bailey_criminal_trials` | `parquet` | 127.20 | `4b63c9a5ac97aeb0` | verified |
| `freelaw_oral_00` | `freelaw_oral_arguments` | `parquet` | 201.76 | `ad95370f0274f7c4` | verified |
| `freelaw_oral_01` | `freelaw_oral_arguments` | `parquet` | 213.42 | `889f53195dd0c97c` | verified |
| `freelaw_oral_02` | `freelaw_oral_arguments` | `parquet` | 211.06 | `e756a8a639e1bad7` | verified |
| `freelaw_oral_03` | `freelaw_oral_arguments` | `parquet` | 212.64 | `2cba6c37497a8d77` | verified |
| `freelaw_oral_04` | `freelaw_oral_arguments` | `parquet` | 212.65 | `484d86eb8d879c13` | verified |
| `kl3m_pacer_docs_00` | `kl3m_federal_pacer_filings` | `tokenized_parquet` | 90.69 | `97d7f9784b1bf45e` | verified |
| `kl3m_pacer_cand_00` | `kl3m_federal_pacer_filings` | `tokenized_parquet` | 79.94 | `24a49ba01633cc62` | verified |
| `kl3m_pacer_cacd_00` | `kl3m_federal_pacer_filings` | `tokenized_parquet` | 75.60 | `3984fa196b748d9f` | verified |
| `kl3m_pacer_ded_00` | `kl3m_federal_pacer_filings` | `tokenized_parquet` | 78.53 | `b3dc0be55bd60026` | verified |
| `kl3m_pacer_flsd_00` | `kl3m_federal_pacer_filings` | `tokenized_parquet` | 79.01 | `699346bf84a80705` | verified |
| `pol_scotus_oral_train` | `scotus_oral_arguments` | `jsonl_xz` | 68.47 | `7f1160ce2cf97516` | verified |
| `pol_scotus_oral_val` | `scotus_oral_arguments` | `jsonl_xz` | 23.15 | `064451ea2786fc2e` | verified |
| `oyez_scotus_2000_2024` | `scotus_oral_arguments` | `parquet` | 53.39 | `450bbfd2bab09732` | verified |
| `congressional_hearings_grouped` | `congressional_investigative_hearings` | `jsonl_grouped` | 39.51 | `79c8ce83b7d11e04` | verified |
| `pol_oig_val` | `oig_investigative_reports` | `jsonl_xz` | 79.96 | `293f294316099015` | verified |
| `pol_nlrb_val` | `nlrb_administrative_hearings` | `jsonl_xz` | 55.83 | `258d4c6feaa55659` | verified |
| `cl_opinions_00000` | `courtlistener_opinions` | `jsonl_gz` | 299.16 | `882e8fc09b673ca4` | verified |

## 3. Investigative Genre Taxonomy and Multi-Profile Corpus Coverage

To map investigative utility across the full deduplicated lake without model hallucination or sampling guesswork, every unique record was evaluated deterministically against eight orthogonal forensic genre profiles declared in config/corpus_profiles.json. Because a single federal PACER filing or criminal trial transcript frequently spans multiple investigative dimensions (for example, a motion to compel answers to civil interrogatories that quotes a sworn deposition and invokes a protective order), profiles are recorded as non-exclusive multi-label indicators alongside each document's primary profile assignment. Every proportion below is paired with its exact two-sided Wilson 95% confidence interval.

Table 2: Investigative Genre Profile Coverage Across All Deduplicated Lake Records (Exact Counts and Wilson 95% Confidence Intervals).

| Investigative Genre Profile | Matching Records | Corpus Prevalence % | Wilson 95% CI (%) |
|---|---:|---:|---:|
| Criminal Trial Transcripts & Witness Examinations | 249,655 | 55.32% | [55.18%, 55.47%] |
| Police Interviews, Officer Statements & Arrest Testimony | 91,446 | 20.26% | [20.15%, 20.38%] |
| Impeachment, Evasive Memory Hedges, Objections & Exhibits | 75,454 | 16.72% | [16.61%, 16.83%] |
| Sworn Depositions, Congressional Hearings & Oral Arguments | 59,239 | 13.13% | [13.03%, 13.23%] |
| Criminal Indictments, Complaints & Plea Agreements | 39,516 | 8.76% | [8.67%, 8.84%] |
| Motions to Compel, Protective Orders & Discovery Disputes | 9,694 | 2.15% | [2.11%, 2.19%] |
| Civil Interrogatories, Rule 33/34/36 & Production Requests | 8,058 | 1.79% | [1.75%, 1.82%] |
| Grand Jury Proceedings, Excerpts & True Bills | 5,394 | 1.20% | [1.16%, 1.23%] |

![Figure 2: Investigative Genre Profile Prevalence Across Full Lake](research-workspace/bulk-legal-transcript-lake-v1/figures/fig2_genre_profile_prevalence.svg)

## 4. Fine-Grained Forensic Discourse Markers and Live FTS5 Search Verification

Beyond broad genre categories, investigative workflows depend on locating concrete procedural artifacts: explicit Rule 33 interrogatories, Rule 34/36 production and admission requests, Rule 37 motions to compel, Rule 26 protective orders and privilege logs, Rule 30 sworn depositions, grand jury references, police/constable arrest accounts and Miranda warnings, evasive witness memory hedges, evidentiary objections, and numbered exhibits. Table 3 reports exact lake-wide counts and Wilson 95% confidence intervals for all twelve discourse markers, while Table 4 verifies sub-second live retrieval against the SQLite FTS5 catalog on the offload drive.

Table 3: Fine-Grained Forensic Discourse Marker Prevalence Across All Verified Lake Records (Exact Counts and Wilson 95% CIs).

| Forensic Discourse Marker | Matching Records | Prevalence % | Wilson 95% CI (%) |
|---|---:|---:|---:|
| Police Officer / Constable / Detective / Miranda | 84,715 | 18.77% | [18.66%, 18.89%] |
| Evidentiary Objection / Sustained / Overruled | 44,501 | 9.86% | [9.77%, 9.95%] |
| Indictment / Plea Agreement / Guilty Plea | 34,270 | 7.59% | [7.52%, 7.67%] |
| Numbered / Lettered Exhibit Anchor | 18,626 | 4.13% | [4.07%, 4.19%] |
| Sworn Deposition / Deponent / Rule 30 | 18,124 | 4.02% | [3.96%, 4.07%] |
| Evasive Memory Hedge (Do Not Recall / Remember) | 16,846 | 3.73% | [3.68%, 3.79%] |
| Direct / Cross / Redirect Examination Turn | 12,429 | 2.75% | [2.71%, 2.80%] |
| Explicit Interrogatory / Rule 33 | 6,097 | 1.35% | [1.32%, 1.39%] |
| Grand Jury / True Bill Reference | 5,394 | 1.20% | [1.16%, 1.23%] |
| Protective Order / Privilege Log / Rule 26 | 5,309 | 1.18% | [1.15%, 1.21%] |
| Motion to Compel / Rule 37 Sanctions | 3,431 | 0.76% | [0.74%, 0.79%] |
| Requests for Production / Admission (Rule 34/36) | 3,008 | 0.67% | [0.64%, 0.69%] |

![Figure 3: Fine-Grained Forensic Discourse Marker Density](research-workspace/bulk-legal-transcript-lake-v1/figures/fig3_discourse_marker_density.svg)

Table 4: Live SQLite FTS5 Retrieval Verification Against Local Catalog (`forensic_lake_catalog.sqlite3`).

| FTS5 Verification Query | Matching Records | Corpus Share % | Wilson 95% CI (%) | Query Latency (ms) |
|---|---:|---:|---:|---:|
| `interrogatory` | 8,058 | 1.79% | [1.75%, 1.82%] | 0.87 |
| `"motion to compel"` | 3,431 | 0.76% | [0.74%, 0.79%] | 6.31 |
| `deposition` | 69,546 | 15.41% | [15.31%, 15.52%] | 5.16 |
| `"grand jury"` | 5,403 | 1.20% | [1.17%, 1.23%] | 2.57 |
| `"protective order"` | 5,309 | 1.18% | [1.15%, 1.21%] | 2.22 |
| `"cross examination"` | 12,432 | 2.75% | [2.71%, 2.80%] | 3.60 |
| `constable OR detective` | 41,483 | 9.19% | [9.11%, 9.28%] | 3.86 |
| `"do not recall"` | 156 | 0.03% | [0.03%, 0.04%] | 2.46 |

## 5. Verbatim High-Signal Excerpts Mined from the Local Data Lake

From the full deduplicated catalog, the indexing pipeline ranked high-signal investigative documents by multi-profile and discourse-marker density, persisted a balanced 500-document high-signal archive (mined_500_high_signal_discovery_transcripts.jsonl on baltor-offload), and distilled a 24-record representative index (data/representative_24_samples.json). Below are twelve real verbatim excerpts sampled across distinct investigative genres directly from the locally stored shards. Each excerpt preserves its exact source record_uid, repository provenance, matched profile tags, and content SHA-256 prefix (with raw Unicode em/en dashes normalized to ASCII hyphens for publication hygiene).

### Excerpt 1: Civil Interrogatories, Rule 33/34/36 & Production Requests

**Record UID:** `kl3m_pacer_docs_00:1525` | **Source:** ALEA KL3M U.S. Federal District PACER Filings (RECAP, N.D. Cal., C.D. Cal., D. Del., S.D. Fla.) | **Words:** 3,116 | **SHA-256 Prefix:** `bb0cc9967be08cdf` | **Markers:** `interrogatory_explicit, rfp_rfa_explicit`

> Id For instance, it served interrogatories and requests for production on the Lybberts. Id The Lybberts asked in interrogatories if the countywould be relying on the affirmative defense of insufficient service of process, jd at 33. The county waited months to respond. ]d When it finally did, the statute of limitations had run on the Lybberts' claim, so they could no longer achieve proper service. ]d at...

### Excerpt 2: Motions to Compel, Protective Orders & Discovery Disputes

**Record UID:** `kl3m_pacer_docs_00:22` | **Source:** ALEA KL3M U.S. Federal District PACER Filings (RECAP, N.D. Cal., C.D. Cal., D. Del., S.D. Fla.) | **Words:** 3,139 | **SHA-256 Prefix:** `fcb3914c3fb0bb36` | **Markers:** `interrogatory_explicit, motion_to_compel, police_arrest_miranda`

> Miller also appeals the District Court’s order striking his motion to compel discovery from the defendants. For the reasons set forth below, we will affirm in part and vacate in part and remand for further proceedings. On August 28, 2002, Miller filed a complaint pursuant to 42 U.S.C. § 1983 in the United States District Court for the Middle District of Pennsylvania. As relevant to this appeal, Miller alleged that he owned property...

### Excerpt 3: Criminal Trial Transcripts & Witness Examinations

**Record UID:** `obo_trials_00:11157` | **Source:** Old Bailey Criminal Trial Proceedings (1674-1913) | **Words:** 229 | **SHA-256 Prefix:** `a1abc29f100e8a5c` | **Markers:** `cross_examination_turn`

> White , to prove that he was at the said Inn, on the 10th, 11th, and 12th of June; but the Witnesses appear'd, upon Cross-examination, to contradict one another, and Hat and While were ordered into Custody. The King's Evidence being positive he was the Man the Jury found him guilty . [Death. See summary.]

### Excerpt 4: Police Interviews, Officer Statements & Arrest Testimony

**Record UID:** `obo_trials_00:799` | **Source:** Old Bailey Criminal Trial Proceedings (1674-1913) | **Words:** 142 | **SHA-256 Prefix:** `b371563e42b25819` | **Markers:** `police_arrest_miranda`

> ...a pair of Grates upon his back, stopp'd him and carry'd him into a house where he was taken into the custody of a Constable; but in Court he pleaded that the Grates were delivered to him, but the Evidence being plain, and that he was taken within Forty yards of the house that was broken open the Jury found him Guilty .

### Excerpt 5: Grand Jury Proceedings, Excerpts & True Bills

**Record UID:** `cl_opinions_00000:3628` | **Source:** CourtListener Public-Domain U.S. Judicial Opinions | **Words:** 23,601 | **SHA-256 Prefix:** `500b75f31c432dc4` | **Markers:** `grand_jury_explicit, cross_examination_turn, plea_indictment_charge`

> Once again, police took Jimerson, Adams and Rainge into custody. Gray subsequently testified before the Cook County grand jury, implicating defendant, Jimerson, Willie Rainge and her boyfriend, Kenny Adams, in the crimes. According to Gray’s grand jury testimony, she had been present in the abandoned building when Schmal had been successively raped by defendant, Adams, Jimerson, and Rainge, made to lie on her stomach, and shot twice in the back of the...

### Excerpt 6: Sworn Depositions, Congressional Hearings & Oral Arguments

**Record UID:** `kl3m_pacer_docs_00:1431` | **Source:** ALEA KL3M U.S. Federal District PACER Filings (RECAP, N.D. Cal., C.D. Cal., D. Del., S.D. Fla.) | **Words:** 2,955 | **SHA-256 Prefix:** `784270f4dd6c72d5` | **Markers:** `sworn_deposition_explicit`

> ...dated December 2, 2015, a motion by plaintiff to strike the note of issue was denied since plaintiff never noticed a deposition of defendant and such deposition was deemed waived. [FN3] On December 2, 2015, defendant filed his instant motion for summary judgment. DISCUSSION Plaintiff's first cause of action for breach of contract alleges that she and...

### Excerpt 7: Criminal Indictments, Complaints & Plea Agreements

**Record UID:** `kl3m_pacer_docs_00:325` | **Source:** ALEA KL3M U.S. Federal District PACER Filings (RECAP, N.D. Cal., C.D. Cal., D. Del., S.D. Fla.) | **Words:** 2,829 | **SHA-256 Prefix:** `8a871f5bd8edf67b` | **Markers:** `plea_indictment_charge`

> History In November 2021, Smith was charged with codefendant, Melissa Hotchkiss (“Hotchkiss”), in a four-count indictment.1 Count 1 charged Hotchkiss with drug possession. Counts 2-4 charged Smith with fifth-degree felony drug possession of methamphetamine (Count 2), cocaine (Count 3), and a fentanyl mix (Count 4). These charges arose from a traffic stop for an alleged turn signal infraction. Smith was driving with a suspended license at that time. Drugs...

### Excerpt 8: Impeachment, Evasive Memory Hedges, Objections & Exhibits

**Record UID:** `kl3m_pacer_docs_00:0` | **Source:** ALEA KL3M U.S. Federal District PACER Filings (RECAP, N.D. Cal., C.D. Cal., D. Del., S.D. Fla.) | **Words:** 2,936 | **SHA-256 Prefix:** `509435373a81d83f` | **Markers:** `courtroom_objection, plea_indictment_charge`

> Mr. Rooks tendered an unconditional guilty plea, but he disputed the Presentence Report (PSR) recommendation that his base offense level reflect the fact that two of his former felony convictions were crimes of violence. The district court overruled the objection and sentenced Mr. Rooks to 90 months in prison and 24 months of supervised release. On appeal, Mr. Rooks asserts the district court erred in denying his...

### Excerpt 9: Motions to Compel, Protective Orders & Discovery Disputes

**Record UID:** `freelaw_oral_00:79` | **Source:** Free Law Project U.S. Appellate Oral Arguments | **Words:** 11,045 | **SHA-256 Prefix:** `7f2e31f0f87b0a3b` | **Markers:** `protective_order_privilege, sworn_deposition_explicit, police_arrest_miranda`

> That something in this... Yeah. The protective order would stop a state court from ordering a trial attorney and a subsequent retrial from turning over materials. Not a trial attorney. Biddick's original trial attorney. Yeah. No. I don't think that this order stops that. I don't think that this protective order prevents that. So what's the big problem? Well, the big problem is... If that's okay, Your Honor, if it...

### Excerpt 10: Grand Jury Proceedings, Excerpts & True Bills

**Record UID:** `pol_scotus_oral_train:134` | **Source:** U.S. Supreme Court Oral Argument Transcripts (Pile of Law & Oyez) | **Words:** 7,072 | **SHA-256 Prefix:** `4edbb61e89782106` | **Markers:** `grand_jury_explicit, evasive_memory_hedge, plea_indictment_charge`

> ...is on direct appeal from an order of the United States District Court for the District of Colombia, dismissing an indictment on the ground that the government had failed to afford a speedy trial. The government appealed directly to this Court pursuant to the old Criminal Appeals Act 18 U.S.C. Section 3731, under the provision that permits an appeal from a judge decision or judgment sustaining a motion and bar when the defendant has not been put in...

### Excerpt 11: Sworn Depositions, Congressional Hearings & Oral Arguments

**Record UID:** `congressional_hearings_grouped:1` | **Source:** U.S. Congressional Committee Hearings (Aggregated Hearing Transcripts) | **Words:** 606 | **SHA-256 Prefix:** `eb1a87ff519461c1` | **Markers:** `profile_match`

> ...be as watchful for the snake oil Let me particularly thank Chairman Bilirakis for his agreement again to serve as subcommittee chairman of this critical work of the Energy and Commerce Committee If there has been any doubt about whether or not the new reenergized Energy and Commerce Committee would be an active player in all of the health care issues that face this Congress and the country let there be no more doubt about it Billy Tauzin Chairman...

### Excerpt 12: Criminal Indictments, Complaints & Plea Agreements

**Record UID:** `pol_oig_val:27` | **Source:** U.S. Office of Inspector General Investigative Reports | **Words:** 929 | **SHA-256 Prefix:** `3a0c4d8083f1f663` | **Markers:** `profile_match`

> The loans were guaranteed by USDA's Rural Business Service. Both owners pled guilty to bank fraud, mail fraud, and money laundering. A Federal court in Kentucky sentenced the owners in February 2009 to 30 months and 27 months of imprisonment, respectively, and held them jointly and severally liable for over $4.5 million in restitution. The other Federal entities participating in the investigation were FBI, IRS, and the Tennessee Valley Authority (TVA)...

## 6. Storage Guardrail Receipts, Cloud Archival Manifest, Limitations, and Governance

Table 5 records the exact post-harvest and post-indexing disk telemetry across both storage mounts alongside the optional lightweight Google Drive cloud archival manifest receipt. All local raw shards and the searchable SQLite FTS5 database remain intact on baltor-offload; cloud sync uses copy-only semantics strictly for lightweight manifests, summary metrics, and the 500-record mined pack.

Table 5: Storage Isolation Guardrails, Offload Footprint, and Cloud Archival Manifest Receipt.

| Telemetry Dimension | Verified Value | Policy Threshold / Boundary | Status |
|---|---:|---:|---|
| Raw Compressed Shards on `baltor-offload` | 2.535 GiB | <= 18.0 GiB cap | PASS |
| SQLite + FTS5 Catalog on `baltor-offload` | 0.931 GiB | Offload ext4 volume only | PASS |
| `baltor-offload` Post-Build Free Space | 181.48 GiB | >= 90.0 GiB floor | PASS |
| Root `/` NVMe Post-Build Free Space | 26.48 GiB | >= 24.0 GiB floor | PASS |
| Bulk Data Bytes Written to Root `/` NVMe | 0 bytes | Strict 0 bytes | PASS |
| Cloud Archival Manifest Push (`tamarel-fast:`) | verified_copy_only (4 files) | Copy-only manifest & mined pack | PASS |
| Sealed Benchmark Increment / Cloud Spend | +0 / $0.00 | Strict 0 / $0.00 | PASS |

Methodological Limitations and Governance Boundaries: (1) Classification scans the first 16,000 normalized characters per record (and up to 4,096 decoded tokens for ALEA KL3M tokenized PACER shards) to sustain deterministic multi-hundred-thousand-document throughput without GPU compute; long multi-hundred-page filings whose discovery dispute appears only in deep appendices may therefore yield conservative lower-bound prevalence counts. (2) Deterministic regular-expression profiles favor transparent, reproducible auditing over semantic recall and may capture procedural citations alongside primary filings. (3) Historical OCR artifacts in public PACER/RECAP PDFs and early-modern spelling variations in Old Bailey proceedings remain faithfully intact in raw shards; only derived excerpts and publication text normalize Unicode em/en dashes to ASCII hyphens to comply with publication hygiene rules. (4) This corpus is strictly isolated from sealed evaluation benchmarks (admitted_sealed_benchmark_increment = 0, provenance = public_domain_bulk_open_corpus_2026) and carries no redistribution warranty beyond each upstream open-access repository license.
