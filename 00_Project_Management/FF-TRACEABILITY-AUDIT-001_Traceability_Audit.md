# Traceability Audit

| Document Control | |
|---|---|
| Document ID | FF-TRACEABILITY-AUDIT-001 |
| Version | 1.0 |
| Prepared by | Claude (AI), for Ayush Dubey |
| Date | 24-Dec-2026 |
| Status | **[ACTUAL]** analysis of the repository, after corrections |
| Related | FF-RTM-001 v3.0, FF-RTT-001 v1.1, FF-DEEP-AUDIT-001 §5–6 |

## 1. Result
Every R1.0 requirement can be followed from objective to system test. The links were mostly present before this audit; **several connected the wrong things**, which an existence check cannot detect.

| Measure | Before | After |
|---|---|---|
| RTM rows with test and UAT columns filled | 0 of 103 | 105 of 105 (2 more rows are "Won't have") |
| Must stories with a system test | 52 of 52 | 52 of 52 |
| Must criteria with a baselined system test | 123 of 124 | 123 of 124, plus a designed test for the last |
| NFRs with a stated verification or gap | 15 of 38 | 38 of 38 |
| Must stories cited by a UAT case | not reported | 47 of 52 |
| Wrong-meaning rule, FR and KPI references found by reading both ends | 12 (7 in FF-PM-007, 5 elsewhere) | 0 known |
| Test-to-story links read for meaning | not done | 192 of 192, none wrong |

For deferred rows, "filled" means marked as not applicable to R1.0.

## 2. Fifteen requirements, objective to UAT
| BR | Objective | FR | Story | Criteria | System tests | UAT | Verdict now |
|---|---|---|---|---|---|---|---|
| BR-03 Bill | BO-01, 06 | FR-CUS-12 | US-010 | AC-010-01..04 | TC-CART-004..008 | UAT-02 | Sound (test data corrected, QI-14) |
| BR-04 Payment | BO-04 | FR-CUS-14 | US-012 | AC-012-01..05 | TC-PAY-001..009, 013 | UAT-02, 03 | Sound |
| BR-05 Delay alerts | BO-06 | FR-CUS-19 | US-017 | AC-017-01, 02 | TC-TRK-006, 007 | UAT-18 | Sound |
| BR-06 Cancellation | BO-05 | FR-CUS-20 | US-019 | AC-019-01..07 | TC-CAN-001..007 | UAT-19..21 | Sound (BRD v1.1 agrees on cost, QI-09) |
| BR-11 Stock | BO-02, 05 | FR-RES-03 | US-026 | AC-026-01 | TC-DISC-010, TC-ORD-017 | UAT-32 | Sound |
| BR-12 Order alerts | BO-02 | FR-RES-08 | US-030 | AC-030-01..03 | TC-ORD-005..007, TC-CAN-007 | UAT-05, 22 | Sound (diagram corrected, QI-22) |
| BR-13 Food ready | BO-03 | FR-RES-10 | US-031 | AC-031-01..03 | TC-ORD-010..012 | UAT-07 | Sound |
| BR-17 Rider offers | BO-03 | FR-RID-04 | US-038 | AC-038-01..03 | TC-DSP-009, 010, 016, TC-PLT-009 | UAT-08 | Sound (KPI-05 redefined, QI-06) |
| BR-18 Timed dispatch | BO-03, 04 | FR-DSP-01 | US-045 | AC-045-01..03 | TC-DSP-001..005 | UAT-10 | Sound by design: arrival test TC-ADD-02 added, not executed |
| BR-19 Delivery proof | BO-04 | FR-RID-08 | US-040 | AC-040-01, 02 | TC-DEL-009..011, TC-PLT-015 | UAT-12, 13 | Sound |
| BR-20 Rider earnings | BO-03 | FR-RID-11 | US-042 | Checklist only | TC-DEL-013 | UAT-35 | Indirect link, now explained (QI-25) |
| BR-22 COD risk | BO-07a | FR-CUS-15 | US-013 | AC-013-01..03 | TC-PAY-014..017 | UAT-14 | Sound |
| BR-23 Live operations | BO-04, 05 | FR-ADM-04 | US-051 | AC-051-01..04 | TC-ADM-006..008, 018 | UAT-37 | Sound |
| BR-24 Configuration | BO-07b | FR-ADM-08 | US-055 | AC-055-01..04 | TC-ADM-010..013 | UAT-40 | Sound |
| BR-26 Payouts | BO-07a | FR-ADM-10 | US-057 | AC-057-01..04 | TC-FIN-001..005, TC-REF-012 | UAT-28, 35, 36, 42, 44 | Sound (BRU-49 applied, QI-23) |

## 3. BO-03, KPI-05 and KPI-06
**Business reason.** Unpaid waiting was the top complaint of all six (simulated) riders. It decides whether riders stay, and rider supply is a launch risk (R-04).

**What was broken.** KPI-05 started at restaurant acceptance, but BRU-15 holds the search back until the food is nearly ready:

| Time | Event | Old KPI-05 | New KPI-05 | KPI-06 |
|---|---|---|---|---|
| 19:00 | Restaurant accepts, prep 20 min | Clock starts | – | – |
| 19:12 | Search starts (19:20 − 6 travel − 2 buffer) | 12 min, target ≤ 3 already missed | Clock starts | – |
| 19:13 | Rider accepts | 13 min | **1 min** | – |
| 19:19 | Rider arrives | – | – | Clock starts |
| 19:22 | Food handed over, 2 min late | – | – | **3 min** |

**How each is calculated now**

| KPI | Formula | Target [ASSUMPTION] | Read with |
|---|---|---|---|
| KPI-05 | Median (rider accepted − search started) | ≤ 3 min | Peak-hour value |
| KPI-06 | Median (picked up − rider arrived) | ≤ 8 min | 75th percentile, and the guardrail below |
| Guardrail | Median (picked up − food ready) | ≤ 5 min | Stops late riders from making KPI-06 look good |

**What they say about operations.** A rising KPI-05 points to rider supply. A rising KPI-06 with a steady KPI-05 points to kitchens running late or optimistic prep times. A rising guardrail means food is waiting for riders. Each has a different owner and fix.

**Remaining weakness.** "Rider arrived" is a manual tap. It should be compared with location data before anyone is paid on it (D-09).

## 4. Broken links repaired
| Finding | Repair |
|---|---|
| RTM v2.0 stopped at sprint level | RTM v3.0, generated from the test and UAT files |
| Four FR and three KPI references wrong in FF-PM-007 | Corrected; two processes now say they have no KPI |
| BR-16 traced to "BO-07", which no longer exists | BO-07b |
| Must requirement FR-ADM-02 sat only under a Should | Also traced to BR-27 |
| "Every requirement has a test" | Reworded; NFR map in FF-RTT-001 §2.1 |

## 5. Still open
1. US-008, 048, 061, 062 and 064 have system tests but no UAT case (QI-34).
2. NFR-USA-03 and NFR-EFF-01 (both Should) have no planned check.
3. TC-ADD-01 to 06 are designed only. Nothing in this project has been executed for real.
4. Links are made through stories. A test listed beside a requirement covers its story, not necessarily that requirement alone.
