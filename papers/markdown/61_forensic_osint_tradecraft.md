---
document_class: "Volume 61 Technical Monograph | Open-Source Investigation Records Research"
title: "Technical OSINT Tradecraft & Pivot Harness: Passive Infrastructure Pivoting, Web Fingerprinting, Logistics Check-Digit Verification, Global Corporate Registries, and Live O0-to-O2 Calibration"
subtitle: "Deterministic Check-Digit Mathematics, Passive DNS/RDAP/Favicon/PDF Attribution, 84 Official Registries, 30 Journalism Playbooks, Stdio MCP Server, and 24-Call Cloud Calibration"
authors: "Forensic Systems Engineering & Open-Source Investigation Research Unit"
date: "2026-12-27"
volume: "Volume 61 (forensic-osint-tradecraft-and-pivot-harness-v1)"
provenance: "Deterministic vectors [own test]; passive DNS/RDAP probe [measured live]; 24-call cloud sweep [measured live]"
benchmark_policy: "Synthetic evaluation dossiers tagged sme_verified: false, admitted_sealed_benchmark_increment: 0"
ethical_boundary: "Strictly lawful, passive, read-only public-record verification; zero active scanning, zero credentialed scraping, zero doxxing"
grid_cell: "cell_osint_strict_forensic_v1 (regime=strict_forensic_calibration, gen=1, sha256=b0479bd05bdf5ac5)"
abstract: "Large language models frequently fail silent mental arithmetic on maritime container, vessel, air waybill, vehicle, and product check digits while hallucinating forgery claims on clean records. We engineer and evaluate a strictly passive, public-record Technical OSINT Tradecraft and Pivot Harness governed by a Rule 01 NodeGrid. The deterministic suite passes 25/25 (100.0%, Wilson 95% CI [86.7%, 100.0%]) [own test] valid and forged identifier vectors across ISO 6346, IMO, MMSI, IATA AWB, ISO 3779 VIN, GS1 GTIN, IEEE MAC OUI, and OEM serial/warranty chronology, alongside live passive DNS/RDAP verification on 3/3 benign reference domains [measured live], 84 deduplicated official global corporate registries, 30 investigative journalism OSINT playbooks, and a live 8-tool stdio JSON-RPC 2.0 MCP server (oc-osint-pivot-mcp). In a 24-call measured live cloud calibration across 3 frontier models, 4 synthetic forensic cases (including a matched clean lawful control), and 2 arms (O0 bare model vs O2 deterministic OSINT harness; total spend $0.0396 under the $0.25 cap), O2 raises overall OSINT composite score from 81.32 (95% bootstrap CI [72.71, 90.31]) to 97.19 ([94.79, 99.17]), yielding a paired O2 minus O0 lift of +15.87 points (5000-resample paired bootstrap 95% CI [+7.78, +23.64]) [measured live]. Exact check-digit forgery detection rises from 0/6 (0.0%, Wilson 95% CI [0.0%, 39.0%]) to 6/6 (100.0%, Wilson 95% CI [61.0%, 100.0%]), infrastructure pivot pass rate rises from 2/3 (66.7%) to 3/3 (100.0%), and lawful-control specificity is preserved at 3/3 (100.0%, Wilson 95% CI [43.9%, 100.0%]) with zero false-positive drift [measured live]."
---

# 1. Motivation, Ethical Boundary & Problem Formulation

Open-source investigation records routinely combine structured global trade identifiers, passive DNS and registration records, web storefront artifacts, PDF metadata, and public corporate filings. Frontier language models operating without deterministic verification tools exhibit two symmetric failure modes: (1) false negatives when multi-digit weighted modulo check digits (ISO 6346 `2^i` mod-11, IMO weighted `7..2` mod-10, ISO 3779 VIN transliteration mod-11, IATA AWB mod-7, GS1 GTIN mod-10) are computed mentally, and (2) false positives when clean lawful supply-chain records are misclassified as fraudulent.

> **Strict Passive & Public-Record Boundary:** Every module, MCP tool, registry portal, and investigative playbook in Volume 61 enforces strictly lawful, passive, read-only public-record verification. The harness performs zero active port scanning, zero credentialed scraping, zero paywall or CAPTCHA circumvention, zero pretexting, and zero private-individual doxxing. All live DNS and RDAP probes execute solely against benign public reference domains (`ietf.org`, `github.com`, `example.org`).

![Figure 1: Passive Technical OSINT Validation and Pivot-Graph Harness Architecture connecting raw inputs, deterministic validators, global registries, journalism playbooks, and the oc-osint-pivot-mcp server.](figures/fig1_osint_architecture_and_pivot_graph.svg)

# 2. Configuration Settings Grid & Deterministic OSINT Core

Every check-digit weight vector, modulus, letter transliteration table, RDAP burst threshold, PDF template burst window, portal quota (`>= 80`), playbook quota (`30`), cloud generation ceiling (`2560`), and statistical resampling parameter (`5000` bootstrap resamples) is externalized in `config/osint_tradecraft_grid.json` (`schema_id: universal.osint_tradecraft_pivot_harness.config_grid.v1`). Mechanical AST scanning (`ZeroHardcodedValuesAstGate`) verifies `0` magic numeric literals across `src/*.py`, and `DomainAgnosticNamingGate` verifies `0` domain-coupled filenames or symbols [own test].

Promotion through `GridLedger` advances `cell_osint_strict_forensic_v1` sequentially across all 7 states (`represented -> applicable -> proposed -> dispatched -> evaluated -> verified -> promoted`). When observed output budget saturates the initial `cloud_output_ceiling` upper bound (`2560`), Boundary Auto-Expansion emits Generation `2` with an expanded upper bound of `3072` [own test].

## 2.1 Supply-Chain, Maritime, Aviation & Hardware Identifier Verification

The deterministic validator engine (`src/identifier_validators.py`) implements exact ISO, IMO, ITU, IATA, GS1, and IEEE standards. Across `25` valid and forged reference vectors (`own test`), overall validation accuracy is **25/25 (100.0%, Wilson 95% CI [86.7%, 100.0%])**, catching **10/10 (100.0%, Wilson 95% CI [72.2%, 100.0%])** forged identifiers while accepting **15/15 (100.0%, Wilson 95% CI [79.6%, 100.0%])** valid identifiers.

| Standard / Validator | Mathematical Rule & Parsed Fields | Forged Example Caught | Valid Baseline | Status |
|:---|:---|:---|:---|:---:|
| `ISO 6346` Container | BIC owner + category (`U/J/Z`) + 6-digit serial; `sum(val[i]*2^i) mod 11 mod 10` | `CSQU3054389` (expected `3`) | `CSQU3054383`, `MSCU6639870` | Pass [own test] |
| `IMO` Vessel Number | 7 digits; `sum(d[i]*w[i]) mod 10`, `w=[7,6,5,4,3,2]` | `IMO 9074724` (expected `9`) | `IMO 9074729`, `IMO 9321483` | Pass [own test] |
| `MMSI` Flag-State MID | 9 digits; station class prefix + ITU MID `[201..775]` flag table | `199123456` (invalid MID) | `353136000` (Panama), `563012340` (SG) | Pass [own test] |
| IATA Master `AWB` | 3-digit carrier prefix + 7-digit serial; `serial mod 7` | `176-12345672` (expected `5`) | `176-12345675`, `020-87654324` | Pass [own test] |
| `ISO 3779` VIN | 17 chars (no `I/O/Q`), WMI + model year + plant; transliteration mod-11 (`10 -> X`) | `1M8GDM9A7KP042788` (exp `X`) | `1M8GDM9AXKP042788`, `1HGCM82633A004352` | Pass [own test] |
| `GS1 GTIN` Barcode | GTIN-8/12/13/14 alternating right-to-left `3,1` weights mod-10 + GS1 prefix | `4006381333935` (expected `1`) | `4006381333931`, `036000291452` | Pass [own test] |
| IEEE `MAC OUI` | 48-bit normalization, first-octet `I/G` multicast & `U/L` local bits, OUI lookup | `00:50:56:ZZ` / VMware OUI flag | `00:50:56:C0:00:08` (VMware) | Pass [own test] |
| OEM Serial / Warranty | Decodes `YYYYWW`/`YYYYMMDD`/`YYJJJ`/`YYWW`; checks invoice/warranty chronology & batch order | Lot `2025W18` vs warranty `2025-02-10` | Lot `2024W40` -> inv `2024-11-15` | Pass [own test] |

## 2.2 Passive DNS/RDAP Infrastructure Pivoting & Web/PDF Fingerprinting

The passive infrastructure engine (`src/infrastructure_pivots.py`) parses MX relays, SPF `include:`/`ip4:`/`ip6:`/`redirect=` chains (filtering commodity cloud providers on an explicit allowlist), DMARC `p`/`sp`/`rua` tags, apex TXT site-verification records, and RDAP creation-date deltas, generating direct passive pivot links for Whoisology, `crt.sh`, SecurityTrails, Censys, RDAP, Wayback CDX, DNSlytics, OpenCorporates, and GLEIF. Table 2 summarizes our live read-only passive probe against `3` benign reference domains (`3/3` DNS live, `3/3` RDAP live) [measured live].

| Reference Domain | Passive DNS | Passive RDAP | Observed MX Hosts | Observed SPF Includes | DMARC Policy | RDAP Registrar |
|:---|:---:|:---:|:---|:---|:---:|:---|
| `ietf.org` | Yes | Yes | `mx.ietf.org` | `_spf.google.com, spf.hostedrt.com` | `none` | Cloudflare, Inc. |
| `github.com` | Yes | Yes | `github-com.mail.protection.outlook.com` | `_netblocks.google.com, _netblocks2.google.com` | `quarantine` | MarkMonitor Inc. |
| `example.org` | Yes | Yes | `Null MX (RFC 7505)` | `None` | `reject` | ICANN |

In parallel, `src/fingerprint_extractor.py` implements pure-Python Shodan-compatible 32-bit signed MurmurHash3 (`http.favicon.hash` over base64-linewrapped bytes) plus SHA-256 favicon digests, HTML analytics/advertising identifier extraction (`GA4`, `UA`, `GTM`, `AdSense`, `Meta Pixel`, `Clarity`, `Yandex Metrika`), cross-domain `TLS SAN` certificate overlap detection, `robots.txt`/`sitemap.xml`/`security.txt` structural hashing, Wayback CDX status-flip and deletion analysis, and PDF `/Creator`/`/Producer`/`/Author`/`/CreationDate` template burst clustering.

# 3. Live 24-Call Cloud OSINT Tradecraft Calibration (O0 vs O2)

To test whether deterministic OSINT validators and pivot graphs measurably improve frontier reasoning, we executed a `24`-call live calibration (`3` frontier models x `4` synthetic OSINT cases x `2` arms `O0` vs `O2`) via `cf.py` at temperature `0.0`, output ceiling `2560`, and `quiet=True`. Measured Cloudflare spend delta for all 24 live calls was **$0.0396 USD** (well beneath the **$0.25 USD** cap; daily cumulative `$0.1605 -> $0.2001`) [measured live]. All 4 synthetic dossiers are tagged `sme_verified: false` and `admitted_sealed_benchmark_increment: 0`.

![Figure 2: Measured live 24-call calibration comparing O0 Bare Model against O2 OSINT Validator and Pivot-Graph Harness across overall composite score, check-digit forgery detection, infrastructure pivot pass rate, and lawful-control specificity with 95% confidence intervals.](figures/fig2_o0_vs_o2_calibration_lift.svg)

| Evaluation Dimension (Measured Live, n=24 Calls) | O0 Bare Model | O2 OSINT Harness | Paired Delta / Lift | Provenance |
|:---|---:|---:|---:|:---|
| Overall OSINT Composite (5000x Bootstrap 95% CI) | 81.32 [72.71, 90.31] | **97.19 [94.79, 99.17]** | **+15.87 [+7.78, +23.64]** | measured live |
| Overall Case Pass Rate (`>= 70.0`, Wilson 95% CI) | 8/12 (66.7% [39.1%, 86.2%]) | **12/12 (100.0% [75.8%, 100.0%])** | +33.3 pp | measured live |
| Check-Digit Forgery Detection (Cases 1 & 3, Wilson 95% CI) | 0/6 (0.0% [0.0%, 39.0%]) | **6/6 (100.0% [61.0%, 100.0%])** | +100.0 pp | measured live |
| Infrastructure Pivot Pass Rate (Case 2, Wilson 95% CI) | 2/3 (66.7% [20.8%, 93.9%]) | **3/3 (100.0% [43.9%, 100.0%])** | +33.3 pp | measured live |
| Infrastructure Pivot Precision (Case 2, 5000x Bootstrap 95% CI) | 83.33% [50.00%, 100.00%] | **100.00% [100.00%, 100.00%]** | +16.67 pp | measured live |
| Lawful-Control Specificity (Case 4, Wilson 95% CI) | 3/3 (100.0% [43.9%, 100.0%]) | **3/3 (100.0% [43.9%, 100.0%])** | +0.0 pp | measured live |
| **Paired Positive / Non-Negative Pairs (n=12)** | Baseline arm | **O2 harness arm** | **7/12 pos (12/12 non-neg)** | measured live |

## 3.1 Disaggregated Per-Model and Per-Case Results

![Figure 3: Disaggregated live composite score lift by frontier model (left) and by OSINT case family (right), demonstrating consistent O0-to-O2 gains across check-digit forgery detection, infrastructure clustering, and clean lawful control specificity.](figures/fig3_model_and_case_lift_matrix.svg)

| Frontier Model (Cloudflare Workers AI) | O0 Mean | O2 Mean | Paired Lift | Forgery Catch (O0 -> O2) | Clean Control (O0 -> O2) |
|:---|---:|---:|---:|:---:|:---:|
| `deepseek-v4.1-flash-1214` | 81.67 | 95.52 | **+13.85** | 0/2 -> 2/2 | 1/1 -> 1/1 |
| `inkling-2-small` | 88.44 | 100.00 | **+11.56** | 0/2 -> 2/2 | 1/1 -> 1/1 |
| `gemma-4-26b-a4b-it` | 73.86 | 96.04 | **+22.19** | 0/2 -> 2/2 | 1/1 -> 1/1 |

| Synthetic OSINT Case ID | Case Class | O0 Mean | O2 Mean | Paired Lift |
|:---|:---|---:|---:|---:|
| `OSINT-C1-MARITIME-FORGERY` | `check_digit_forgery` | 68.33 | 96.67 | **+28.33** |
| `OSINT-C2-SHELL-INFRA-CLUSTER` | `infrastructure_pivot` | 90.00 | 100.00 | **+10.00** |
| `OSINT-C3-HARDWARE-COUNTERFEIT` | `check_digit_forgery` | 68.61 | 93.75 | **+25.14** |
| `OSINT-C4-CLEAN-LAWFUL-CONTROL` | `clean_lawful_control` | 98.33 | 98.33 | **+0.00** |

The disaggregated results confirm the exact structural hypothesis: bare models (`O0`) fail `0/6` exact check-digit forgery checks across maritime (`OSINT-C1-MARITIME-FORGERY`, `+28.33` lift) and hardware (`OSINT-C3-HARDWARE-COUNTERFEIT`, `+25.14` lift) dossiers and miss multi-signal shell-cluster evidence on `1/3` models (`OSINT-C2-SHELL-INFRA-CLUSTER`, `+10.00` lift). Grounding the same models with our deterministic validator and pivot-graph pre-audit (`O2`) lifts exact check-digit forgery detection to `6/6 (100.0%)` and infrastructure pivot precision to `100.00%` while preserving `3/3 (100.0%)` specificity on the matched clean lawful control (`OSINT-C4-CLEAN-LAWFUL-CONTROL`, `0.00` false-positive drift).

# 4. Global Corporate Registries (84 Portals), 30 Playbooks & Stdio MCP Server

To operationalize passive investigative pivoting end-to-end, the harness ships `data/corporate_registry_portals_80.jsonl` containing **84 deduplicated official public-record portals** (exceeding the `>= 80` quota) spanning Europe (including EU BRIS, UK Companies House PSC, Germany Handelsregister, France RNE, Switzerland Zefix, Netherlands KVK, Luxembourg LBR, Ireland CRO, Cyprus, Malta), North America (SEC EDGAR, OFAC, SAM.gov, IRS 990, DE/WY/NV/NY/CA/FL/TX Secretary of State portals, Canada SEDAR+), Asia-Pacific (HK CR, Singapore ACRA, Japan NTA/EDINET, Korea DART, Australia ASIC/ABR, NZ, India MCA), Middle East & Africa (UAE NER/DIFC/ADGM, South Africa CIPC), Latin America (Brazil CNPJ, Mexico SIGER, Panama), Offshore registries, Maritime/Aviation (`IMO GISIS`, `Equasis`, `BIC`, `ITU MARS`, `FAA`, `ADS-B Exchange`), Customs (`UN Comtrade`), Hardware (`NHTSA vPIC`, `Verified by GS1`), and IP (`WIPO PATENTSCOPE`, `Espacenet`).

![Figure 4: Coverage distribution of the 84 official global corporate and sector registries by region/domain (left) and the 30 investigative journalism technical OSINT playbooks by discipline (right).](figures/fig4_global_registry_and_playbook_coverage.svg)

| Region / Sector Cluster | Portal Count | Representative Official Public-Record Portals |
|:---|---:|:---|
| Europe | 28 | EU Business Registers Interconnection System (BRIS); EU Financial Sanctions Map & Consolidated List; EU TED Tenders Electronic Daily |
| North America | 16 | US SEC EDGAR Public Filings Database; US OFAC Sanctions List Search (SDN / Non-SDN); US SAM.gov Federal Exclusion & Entity Search |
| Asia-Pacific | 11 | Hong Kong Companies Registry e-Services Portal; Singapore ACRA BizFile+ Entity Search; Japan National Tax Agency Corporate Number Site |
| Global | 8 | GLEIF Legal Entity Identifier (LEI) Search; OpenCorporates Global Company Database; OpenSanctions Consolidated Entities |
| Maritime & Logistics | 7 | IMO GISIS Public Ship & Company Particulars; Equasis Maritime Safety & Ownership Database; BIC Bureau International des Containers Code Lookup |
| Middle East & Africa | 4 | UAE National Economic Register (NER); Dubai DIFC Public Corporate Register; Abu Dhabi ADGM Registration Authority Register |
| Latin America | 3 | Brazil Receita Federal CNPJ Public Inquiry; Mexico SIGER Public Registry of Commerce; Panama Public Registry (Registro Publico) |
| Offshore & Special | 3 | Cayman Islands General Registry Search; Jersey Financial Services Commission Registry; Bermuda Registrar of Companies Public Search |
| Hardware & Vehicles | 2 | US NHTSA vPIC Vehicle Identification Number Decoder; GS1 Verified by GS1 Global GTIN Lookup |
| Intellectual Property | 2 | WIPO PATENTSCOPE & Global Brand Database; EPO Espacenet & USPTO Patent Public Search |

## 4.1 Live Stdio JSON-RPC 2.0 MCP Server (`oc-osint-pivot-mcp`)

The pure-stdlib executable `bin/oc-osint-pivot-mcp` (backed by `src/osint_mcp_server.py`) implements the JSON-RPC 2.0 MCP stdio protocol (supporting both newline-delimited JSON and `Content-Length` framing) and exposes **8 deterministic passive OSINT tools**: `validate_iso6346`, `validate_imo_awb`, `decode_vin_gtin`, `analyze_serial_warranty`, `extract_web_fingerprints`, `parse_dns_mx_whois`, `lookup_corporate_registries`, and `recommend_osint_playbooks`. Live subprocess testing verified `8/8` handshake and tool responses (`responses_ok: True`) [own test].

## 4.2 Complete 30 Investigative Journalism Technical OSINT Playbook Catalog

| ID | Discipline | Playbook Title | Linked MCP Tools |
|:---|:---|:---|:---|
| `OSINT-PB-01` | Infrastructure & DNS | Follow-the-MX & Custom Mail Relay Pivoting | `parse_dns_mx_whois, lookup_corporate_registries` |
| `OSINT-PB-02` | Infrastructure & DNS | Follow-the-SPF Include & IPv4/IPv6 CIDR Chains | `parse_dns_mx_whois` |
| `OSINT-PB-03` | Infrastructure & DNS | DMARC RUA Mailbox & Subdomain Policy Attribution | `parse_dns_mx_whois, lookup_corporate_registries` |
| `OSINT-PB-04` | Infrastructure & DNS | DNS TXT Site-Verification Ownership Clustering | `parse_dns_mx_whois` |
| `OSINT-PB-05` | Infrastructure & DNS | RDAP Creation-Date Burst & Registrar Pattern Pivoting | `parse_dns_mx_whois, lookup_corporate_registries` |
| `OSINT-PB-06` | Web & Fingerprint | Certificate Transparency (crt.sh) Subdomain & TLS SAN Discovery | `extract_web_fingerprints, parse_dns_mx_whois` |
| `OSINT-PB-07` | Web & Fingerprint | Follow-the-Analytics-ID (GA4, UA, GTM, AdSense, Meta Pixel) | `extract_web_fingerprints` |
| `OSINT-PB-08` | Web & Fingerprint | Shodan-Compatible Favicon MurmurHash3 & Structural Fingerprinting | `extract_web_fingerprints` |
| `OSINT-PB-09` | Web & Fingerprint | Wayback CDX Deleted-Evidence & Silent Policy-Rewrite Recovery | `extract_web_fingerprints` |
| `OSINT-PB-10` | Web & Fingerprint | robots.txt, sitemap.xml & security.txt Structural Fingerprinting | `extract_web_fingerprints` |
| `OSINT-PB-11` | Document Forensics | PDF /Creator, /Producer, /Author & Creation-Burst Attribution | `extract_web_fingerprints` |
| `OSINT-PB-12` | Document Forensics | EXIF / XMP / ICC Media Pipeline & Software Provenance Audit | `recommend_osint_playbooks` |
| `OSINT-PB-13` | Supply Chain & Logistics | Follow-the-Container (ISO 6346 Check-Digit & BIC Owner Audit) | `validate_iso6346, lookup_corporate_registries` |
| `OSINT-PB-14` | Supply Chain & Logistics | Follow-the-Vessel (IMO Checksum, MMSI MID & AIS Dark-Gap Analysis) | `validate_imo_awb, lookup_corporate_registries` |
| `OSINT-PB-15` | Supply Chain & Logistics | Air Cargo Manifest & IATA Air Waybill (AWB Mod-7) Verification | `validate_imo_awb, lookup_corporate_registries` |
| `OSINT-PB-16` | Supply Chain & Logistics | Customs HS-Code Mirror-Trade & Transshipment Triangulation | `lookup_corporate_registries` |
| `OSINT-PB-17` | Hardware & Product Forensics | ISO 3779 Vehicle Identification Number (VIN) & Recall Audit | `decode_vin_gtin, lookup_corporate_registries` |
| `OSINT-PB-18` | Hardware & Product Forensics | GS1 GTIN-13 / UPC Barcode Prefix & Counterfeit Label Forensics | `decode_vin_gtin, lookup_corporate_registries` |
| `OSINT-PB-19` | Hardware & Product Forensics | OEM Serial, Factory Lot Date-Code & Backdated Warranty Analysis | `analyze_serial_warranty` |
| `OSINT-PB-20` | Hardware & Product Forensics | IEEE MAC OUI Hardware Provenance & Virtualization Boundary Audit | `decode_vin_gtin` |
| `OSINT-PB-21` | Corporate & Financial | Multi-Hop UBO, Officer Graph & Registered-Agent Clustering | `lookup_corporate_registries` |
| `OSINT-PB-22` | Corporate & Financial | Cross-Border Corporate Registry & GLEIF LEI Parent Reconciliation | `lookup_corporate_registries` |
| `OSINT-PB-23` | Corporate & Financial | Public Securities Filing (EDGAR / SEDAR+ / EDINET) Exhibit Pivoting | `lookup_corporate_registries` |
| `OSINT-PB-24` | Corporate & Financial | Sanctions, Debarment & PEP Screening Without False-Positive Collisions | `lookup_corporate_registries` |
| `OSINT-PB-25` | Corporate & Financial | Nonprofit Tax Filing (IRS 990 / Charity Commission) Grant-Flow Tracing | `lookup_corporate_registries` |
| `OSINT-PB-26` | Intellectual Property | Patent, Trademark & Design-Filing Inventor-to-Shell Linking | `lookup_corporate_registries` |
| `OSINT-PB-27` | Verification & Field Tradecraft | Chronolocation & Solar Shadow-Geometry Verification | `recommend_osint_playbooks` |
| `OSINT-PB-28` | Verification & Field Tradecraft | Geolocation Landmarks & Multi-Temporal Satellite Change Verification | `recommend_osint_playbooks` |
| `OSINT-PB-29` | Investigative Journalism | Public-Record / FOIA Request Chaining & Appeal Hygiene | `lookup_corporate_registries` |
| `OSINT-PB-30` | Investigative Journalism | Right-of-Reply Non-Tip-Off Protocol & Pre-Publication Verification | `extract_web_fingerprints, parse_dns_mx_whois, lookup_corporate_registries` |

# 5. Offline Studio, Limitations & Reproducibility Manifest

The zero-CDN interactive workbench (`FORENSIC_OSINT_TRADECRAFT_STUDIO.html`) embeds client-side JavaScript implementations of the exact `ISO 6346`, `IMO`, `AWB`, `ISO 3779 VIN`, and `GS1 GTIN` validators alongside searchable tables for all `84` registries, all `30` journalism playbooks, and all `24` live `O0 -> O2` model responses (`node --check` verified).

## Limitations & Epistemic Scope

- **Synthetic Evaluation Boundary:** All 4 cloud calibration dossiers use synthetic domain-neutral entities (`sme_verified: false`, `admitted_sealed_benchmark_increment: 0`) and do not modify sealed benchmark counts.
- **Passive Corroboration Principle:** A check-digit mismatch can reflect an OCR transcription typo rather than intentional fraud; similarly, a shared CDN certificate or registered agent can occur legitimately. Every playbook requires multi-source corroboration and a documented right-of-reply before drawing investigative conclusions.
- **Reproducibility Digests:** Deterministic receipt SHA-256 `e4fac06b489eea5a`; live 24-call cloud receipt SHA-256 `4161799a36bf3607`; portals SHA-256 `17533a99068081df`; playbooks SHA-256 `89e12a907f8a6a86`.
