# Cross-Document Consistency Audit

| Document Control | |
|---|---|
| Document ID | FF-CROSS-DOCUMENT-CONSISTENCY-001 |
| Version | 1.0 |
| Prepared by | Claude (AI), for Ayush Dubey |
| Date | 24-Dec-2026 |
| Status | **[ACTUAL]** comparison of the repository's documents, after corrections |
| Related | FF-QUALITY-ISSUE-REGISTER-001 |

## 1. Document pairs
| Pair | Contradiction found | Issue | Now |
|---|---|---|---|
| BRD ↔ SRS set | 40 rules against 49; who pays for grace-period cancellations | QI-09 | Agree (BRD v1.1) |
| SRS ↔ stories | Dispatch tie-break; who creates menu categories | QI-10 | Agree |
| Stories ↔ criteria | US-025 wording | QI-10 | Agree |
| Criteria ↔ tests | 10–15 s and 30 s location intervals looked like one value | QI-10 | Two intervals, defined separately |
| Tests ↔ UAT | Both expected a packaging charge that R1.0 lacks | QI-14 | Agree |
| Objectives ↔ KPIs | KPI-05 against BRU-15; KPI-07 against KPI-08 | QI-06, 07 | Agree |
| Scope ↔ MVP plan | R1.1 items listed as in scope without a release | QI-09 | Release split stated |
| Models ↔ rules | Geofence step, acceptance gateway, COD shortfall, refund timing | QI-21 to 24 | Agree |
| Test plan ↔ scope | iOS tested though out of scope | QI-19 | Removed |
| Deployment ↔ status | No contradiction: deployment documents say nothing was deployed | – | Agree |
| Portfolio ↔ project | Delivery-OTP story, exception list, criteria count | QI-04, 27 | Agree |

## 2. Values that must match
| Value | Current figure | Defined in |
|---|---|---|
| Business requirements | 31 | FF-BRR-001 |
| Functional / non-functional requirements | 88 / 38 | FF-FRD-001 / FF-NFRD-001 |
| Business rules | 49 | FF-BRC-001 |
| Stories, points | 66, 243 | FF-US-001 |
| Acceptance criteria | 133 numbered | FF-AC-001 |
| System tests / UAT cases | 192 / 46 | FF-TC-001 / FF-UATC-001 |
| Order completion / cancellation | ≥ 94 % / ≤ 6 % | FF-OBJ-001 |
| Rider accepts, from search start | ≤ 3 min | FF-OBJ-001 |
| Margin per order, average fee ₹25 | ₹5.50; ₹3.25 after CR-08 | FF-OBJ-001 |
| Peak load / design / stress run | 100 / 300 / 600 orders per hour | FF-ACL-001 / FF-NFRD-001 / FF-TST-001 |
| COD cap / rider cash limit | ₹800 / ₹2,000 | FF-BRC-001 |

`check_repository.py` tests the most error-prone of these on every run.

## 3. Differences kept on purpose
- **Older versions stay.** RTM v1.1 and v2.0, the Phase 2 requirement collections and the superseded audit describe their own date.
- **Workshop rule numbers.** FF-MOM-005 and FF-GAP-001 use provisional rule IDs. BRD Appendix B maps them.
- **MVP plan totals.** FF-RPM-001 shows 204 points before D-13 and 191 after. Both are right for their date.
- **Generators.** The Phase 4 and 7–11 scripts are records and were not brought fully up to date. Re-running them would undo corrections; the README says so.
