# Production Readiness Assessment – FoodFlow R1.0

| Document Control | |
|---|---|
| Document ID | FF-PRA-001 |
| Version | 1.0 – Submitted for Gate 11 |
| Owner | Ayush Dubey, Business Analyst, with Karan Malhotra, PM (fictional) |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA), Vikram Singh (Ops), Priya Nair (Finance), Meera Joshi (Support) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: as at 25-Feb-2027, 16:00) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |

> ⚠ **[SIMULATED]** The assessment method is real; the evidence it cites is part of a training scenario. Nothing has been deployed.

## 1. Purpose
The deployment readiness checklist (FF-DRC-001) asks *"is every task done?"*. This assessment asks a harder question: **"if we open to the public tomorrow, what is most likely to go wrong, and are we able to see it and handle it?"** It judges readiness by **dimension**, names the residual risks, and gives the Sponsor one recommendation.

**Rating:** 🟢 Ready · 🟡 Ready with accepted risk (named, owned, monitored) · 🔴 Not ready.

## 2. Assessment by Dimension
| # | Dimension | Question | Evidence | Rating | Residual risk |
|---|---|---|---|---|---|
| 1 | **Functional fit** | Does it do what the business accepted? | Gate 10: 46 of 46 UAT cases passed after the 25-Feb re-runs of UAT-36 and UAT-43. Must ACs 119/123 verified (+ AC-039-05 by UAT); 4 have deferred minor defects | 🟢 | 7 known issues, all minor or cosmetic (FF-RN-001 §5) |
| 2 | **Performance** | Will it be fast enough at pilot peak? | 600 orders/h peak run passed, except Home p90 2.2 s on low-end phones (DEF-018) – **accepted by the Sponsor (OI-02)** | 🟡 | Conversion on budget phones; alert A-08; fix in hypercare |
| 3 | **Reliability and recovery** | Can we survive a failure? | Idempotency and webhook tests passed; restore drill 2 h 10 min (RTO 4 h); rollback rehearsed in 18 min | 🟢 | No second SMS provider; no paid push support |
| 4 | **Security and privacy** | Is personal data and money protected? | OWASP/MASVS scan clean; object-level access fixed (DEF-003); DPDP checklist signed by the legal advisor; contractor access reduced | 🟡 | No external penetration test (R-23, accepted for the pilot) |
| 5 | **Integrations** | Are production connections proven? | FF-IVC-001 and FF-PGV-001: live payment and refund, OTP on 3 networks, maps fallback, offers ≤ 2.1 s | 🟢 | First real settlement on 28-Feb to reconcile line by line |
| 6 | **Operability** | Will we know when something is wrong? | Technical monitoring plus 8 business alerts (FF-TECH-001 §7) routed to the on-call phone | 🟢 | Alert thresholds are first guesses; tune in week 1 |
| 7 | **Supportability** | Can people fix and explain problems without the project team? | Hypercare rota; user manual; KT sessions KT-01..06 (FF-KTP-001); runbooks | 🟡 | The 2 contract developers who wrote dispatch and payments leave on 26-Feb **[ASSUMPTION]**; recommendation D-18 |
| 8 | **Business readiness** | Are restaurants, riders and staff ready? | 27 restaurants, 42 riders (LRC-01/02); Ops, Support and Finance trained 25-Feb; partner messages ready | 🟢 | Only 3 restaurants and 5 riders used the system in UAT; the other 24 restaurants are first-time users on day 1 |
| 9 | **Financial controls** | Will money flows be right and auditable? | Statements, invoices and COD reconciliation accepted in UAT; maker-checker on payouts; D-14 and D-16 procedures in place | 🟢 | First weekly payout (03-Mar) is the real test; BA and Finance review it together |
| 10 | **Compliance** | Are legal obligations met for launch? | BR-27 checklist CR-01..10 signed by the legal advisor; GST invoices with approved rates; DLT SMS; Play policies | 🟡 | Tax treatment (DQ-20) and rates are simulated approvals in this case study; CR-08 (gig-worker social security) on watch (R-19) |
| 11 | **Configuration** | Are the rule values the business approved actually loaded? | 43 parameters checked against the rules catalogue, maker-checker (FF-TECH-001 §6) | 🟢 | Found during the check: **TBD-02 (restaurant penalty) had never been decided**. Closed by Ops + Finance at ₹0 for the pilot; SRS TBD log updated (v1.2) |

**Summary:** 7 🟢, 4 🟡, 0 🔴.

## 3. The Five Things Most Likely to Go Wrong on Day 1
| # | Scenario | Likelihood | Early signal | Prepared response |
|---|---|---|---|---|
| 1 | A restaurant's tablet sleeps or loses Wi-Fi, so orders time out | High | Alert A-01; Ops board "Not accepted" | Ops calls within 2 min; pause store; tablet check at 10:00 |
| 2 | Not enough riders at the lunch or dinner peak | Medium | Alert A-04 | Ops calls standby riders; manual assignment; pause far restaurants |
| 3 | Gateway delays confirmations | Low–Med | Alert A-03 | Pending-order job; COD message if eligible; gateway escalation |
| 4 | Restaurants confused by first statements or cancellations | Medium | Support calls | Release notes and partner messages; cancellation and pay table (FF-BUM-001 §3.5) |
| 5 | Riders miss offers on low-end phones | Medium | Alert A-05; offer time-outs | Manual assignment; check phone settings at hub (battery saver) |

## 4. Assumptions This Assessment Depends On
| ID | Assumption | If wrong |
|---|---|---|
| PA-1 | Demand on day 1 is well below the tested peak (600/h) | Performance risk rises; alert A-08 / A-05 |
| PA-2 | Contract developers leave on 26-Feb | If they stay a week (D-18), Supportability turns 🟢 |
| PA-3 | Restaurant agreements do not promise a money penalty amount (TBD-02 = ₹0) | Legal to confirm; amend the welcome message if needed |

## 5. Recommendation
**[RECOMMENDATION] Ready for go-live on Fri 26-Feb 11:00, with the 4 🟡 risks accepted and owned.** One additional recommendation for the Sponsor:

**D-18 – keep one contract developer through hypercare (26-Feb – 05-Mar).** The dispatch engine and payment module were mainly written by the contract developers. KT-04 covered them, but week 1 is when production surprises happen. Cost: about one developer-week from contingency. Finance to confirm the exact amount; the D-15 extension rate suggests roughly ₹0.11 L **[ASSUMPTION]**. Without it, a dispatch defect in week 1 would be fixed by someone who has read the code but never changed it.
