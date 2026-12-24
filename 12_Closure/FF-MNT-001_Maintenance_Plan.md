# Maintenance Plan – FoodFlow after Hypercare

| Document Control | |
|---|---|
| Document ID | FF-MNT-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: MB-07 (QI-39). Before that: v1.0 – Approved at Gate 12 |
| Owner | Ayush Dubey, Business Analyst, with Neha Kapoor, CTO (fictional) |
| Reviewers | Karan Malhotra (PM), Priya Nair (Finance), Vikram Singh (Ops) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Written | 15-Dec-2026 (project calendar: 05-Mar-2027) |
| Status | **Approved – Gate 12** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Related | FF-PB-001 (backlog), FF-CHG-001 v1.3, FF-ISR-001, FF-SLA-001, FF-PLM-001, FF-BUDGET-001 §4 (maintenance excluded from project budget) |

> **[ACTUAL] BA work · [SIMULATED] context.** Priorities and reasoning are the BA's. The evidence (hypercare tickets) is simulated; capacity and cost figures are **[ASSUMPTION]** for Finance and the CTO to confirm.

## 1. Purpose
The project ends on 05-Mar; the product does not. This plan answers: **who looks after FoodFlow from 08-Mar, what work is waiting, in what order, at what cost, and how changes stay controlled** once there is no project team.

## 2. Ownership from 08-Mar-2027
| Area | Owner | Replaces (project role) |
|---|---|---|
| Product backlog and priorities | **Arjun Rao, Product Owner** | BA + PM |
| Requirements, rules catalogue, traceability | Product Owner, with a part-time BA if R1.1 is funded (§7) | Ayush Dubey, BA |
| Code, releases, environments, alerts | Neha Kapoor, CTO, with in-house developers 1 and 2 | Contract developers (last one leaves 05-Mar, D-18) |
| Testing of releases | QA (0.5 FTE) | Rahul Verma, QA Lead |
| Business configuration changes (fees, zones, limits) | Ops Head and Finance via the admin console, maker-checker | – |
| Change control | Weekly 30-min product review (PO chairs; CTO, Ops, Finance) | Change control board |

**Rule kept from the project:** a change to a business rule value is made only after its owner (FF-BRC-001 column "Owner") approves it, and the rules catalogue version is updated first. Hypercare showed why: the TBD-02 gap (R-28) came from a log nobody owned.

## 3. Types of Maintenance
| Type | Meaning | FoodFlow examples | Share of capacity [ASSUMPTION] |
|---|---|---|---|
| Corrective | Fix defects | DEF-020, DEF-024, UDEF-07 | 15 % |
| Adaptive | Keep working as the environment changes | Android target API updates, gateway API versions, DLT templates, tax rate changes | 10 % |
| Perfective | Improve or add features | R1.1 stories and change requests | 60 % |
| Preventive | Reduce future risk | Production config review, dependency patches, backup drills, pen test | 15 % |

## 4. R1.1 Scope – Re-ranked with Hypercare Evidence [RECOMMENDATION]
The R1.1 backlog (13 Should stories, 47 pts, plus change requests) was ranked in Phase 7 **before anyone used the product**. Hypercare gives evidence, so the BA recommends re-ranking:

| New rank | Item | Pts | Old rank | Evidence | Why this rank |
|---|---|---|---|---|---|
| 1 | US-044 SOS button | 3 | 1 | – | Rider safety; no evidence needed |
| 2 | US-043 Hindi rider app | 5 | 4 | TKT-004 (5 riders), DIS-03 | Riders declining offers they can't read hurts KPI-05 |
| 3 | US-060 KPI dashboard | 5 | 12 | Ops spends ≈ 1 h/day on the KPI sheet | Week-4 recalibration and D-09 need reliable numbers |
| 4 | US-032 Item unavailable in an accepted order | 5 | 5 | TKT-018 | Avoids full cancellations (KPI-04, KPI-08) |
| 5 | CHG-02 Ops edits address before pickup | 3 | – | TKT-014 | Avoids cancel-and-reorder |
| 6 | CHG-13 IFSC validation | 1 | – | TKT-011 | Payout accuracy; 1 pt |
| 7 | CHG-06 Delivery instructions | 1 | – | UFB-19 | Cheap; helps riders (KPI-09) |
| 8 | Fixes: UDEF-07, DEF-020, DEF-024 | ≈ 2 | – | TKT-022..024 | Clear the known-issue list |
| | **R1.1 total** | **≈ 25** | | | Fits ≈ 28 pts capacity (§7) |
| R1.2 | US-063 masked calling (5), US-011 promo codes (3, needs TBD-06), US-003 (2), US-023 (3), US-027 (2), US-033 (5), US-034 (2), US-035 (5), US-066 (2), CHG-08 (2) | 31 | 2–13 | Promo codes moved down: no growth target is missed yet, and TBD-06 (budget cap) is still undecided | |
| Assess | CHG-03 KOT, CHG-09, CHG-10, CHG-11, CHG-12 | – | – | TKT-007 (1 restaurant) | Decide at the week-4 review |

**Challenge to the Sponsor:** promo codes were rank 2 because the Sponsor wanted a growth lever. After week 1 the problems are **supply and operations** (rider peak supply, wait at pickup), not demand. Spending R1.1 on promo codes would push more orders into a system that already struggles at 19:00–21:00.

## 5. Maintenance Backlog (non-feature work)
| ID | Item | Type | Source | Owner | Target |
|---|---|---|---|---|---|
| MB-01 | UDEF-07 rider earnings format "₹45.00" | Corrective | TKT-022 | CTO | R1.1 app release |
| MB-02 | DEF-020 invalid zone file error page | Corrective | TKT-023 | CTO | R1.1 |
| MB-03 | DEF-024 "last updated" counter | Corrective | TKT-024 | CTO | R1.1 |
| MB-04 | Production configuration review step in every release checklist | Preventive | TKT-009, LL-09 | CTO | Before next release |
| MB-05 | CHG-13 IFSC validation | Perfective | TKT-011 | PO | R1.1 |
| MB-06 | Gateway incident report; assess a backup payment method | Preventive | TKT-005 | CTO + Finance | Before city 2 |
| MB-07 | Write a reconciliation rule for the gateway-fee GST line (none exists) and update the template | Corrective (documentation) | TKT-008 | Finance + PO | Done in template; catalogue note by 12-Mar |
| MB-08 | Assess a second SMS provider (IF-03) | Preventive | TKT-017 | CTO | Week 6 |
| MB-09 | Monthly dependency and security patches | Preventive | NFR-SEC | CTO | Monthly |
| MB-10 | Android target API level update (Google Play requires apps to target a recent API level each year [PUBLIC-UNVERIFIED]) | Adaptive | FF-TECH-001 §4 | CTO | Before the Play deadline |
| MB-11 | Quarterly backup restore drill | Preventive | NFR-REC-01 | CTO | Quarterly |
| MB-12 | External penetration test | Preventive | R-23 | CTO + Sponsor | Before city 2 |
| MB-13 | Staging dry run: open a second zone by configuration only | Preventive | KPI-14, BO-07b | CTO + Ops | Week 8 |
| MB-14 | Renewals calendar: domain, TLS certificates, DLT templates, Play account, app signing key custody check | Adaptive | FF-SCH-001, FF-HIH-001 | CTO | Calendar set by 12-Mar |
| MB-15 | Gig-worker social security contribution: confirm rate and start date (CR-08) | Adaptive (compliance) | FF-OBJ-001 §6 | Finance + Legal | Before month-6 margin review |

## 6. Release Cadence
| Release type | Cadence | Window | Approval |
|---|---|---|---|
| Backend / web | Every 2 weeks | Outside operating hours, 24 h notice to restaurants (NFR-AVL-02) | PO + CTO |
| Android apps | Monthly, staged rollout | Submit early; release with managed publishing (FF-TECH-001 §4) | PO + CTO |
| Hotfix | When needed for Sev 1–2 | Any time; restaurant notice if possible | CTO; PO informed |
| Configuration change | As needed | Maker-checker in admin console | Rule owner (FF-BRC-001) |

Every release keeps the project habits that worked: release notes with known issues, regression checklist (FF-RGC-001), traceability of each story to its acceptance criteria.

## 7. Capacity and Cost [ASSUMPTION – Finance and CTO to confirm]
| Item | Monthly cost (₹) | Note |
|---|---|---|
| 2 in-house developers | 2,50,000 | Already employed; ~70 % on features, ~30 % on support and maintenance |
| QA 0.5 FTE | 40,000 | |
| DevOps 0.2 FTE | 30,000 | |
| Hosting and third-party services | 60,000 | Grows with orders (maps, SMS, gateway fees are per-order operating costs) |
| **Run cost** | **≈ 3,80,000 / month** | Not in the project budget (FF-BUDGET-001 §4) |
| Optional: part-time BA (0.5 FTE) for R1.1 and the week-4 recalibration | 45,000 | [RECOMMENDATION] at least until week 8 |

**Capacity:** 2 developers ≈ 10 pts/week; after support work ≈ 7 pts/week ≈ **28 pts in the 4 weeks to R1.1 (target 26-Mar)**. The full R1.1 + R1.2 list (≈ 56 pts) does not fit: it needs ≈ 8 weeks or more developers. That is why §4 splits it.

## 8. Handover of Living Documents
| Document | Keeps being updated by | Rule |
|---|---|---|
| FF-BRC-001 rules catalogue | PO | Updated **before** a rule value changes |
| FF-PB-001 backlog | PO | Re-ranked at every product review |
| FF-CHG-001 change register | PO | Every request logged, even if rejected |
| FF-RTM-001 traceability | PO / part-time BA | New stories traced to BR and ACs before build |
| FF-TECH-001 technical documentation | CTO | Incident notes added after every Sev 1–2 (started in §10 of v1.1) |
| FF-PLM-001 monitoring plan | PO | Thresholds changed only with a logged reason |
| FF-SRS-001 §9 open-items (TBD) log | PO | Reviewed at every monthly business review (lesson R-28) |
