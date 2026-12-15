# Go-Live Approval Document – FoodFlow R1.0 Pilot

| Document Control | |
|---|---|
| Document ID | FF-GLA-001 |
| Version | 1.0 – Submitted for Gate 11 |
| Owner | Ayush Dubey, Business Analyst, with Karan Malhotra, PM (fictional) |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA), Vikram Singh (Ops), Priya Nair (Finance), Meera Joshi (Support) – fictional |
| Approver | Arjun Rao, Sponsor – decision taken by the learner on the Sponsor's behalf at Gate 11 |
| Written | 15-Dec-2026 (project calendar: go/no-go meeting 25-Feb-2027, 16:00) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |

> ⚠ **[SIMULATED]** No software exists and nothing has been deployed or released. Approving Gate 11 approves the **simulated** go-live within this case study only. No signature is collected or reproduced.

## 1. Decision Requested
**Approve the public go-live of FoodFlow R1.0 in the Indore pilot zone on Fri 26-Feb-2027 at 11:00 IST, and accept the handover of the platform from the project team to business-as-usual.**

| What goes live | Version |
|---|---|
| Backend, restaurant dashboard, admin panel | 1.0.0 (RC2.3) – deployed to production 25-Feb 13:00, zone switched **off** [SIMULATED] |
| Customer app (Android) | 1.0.0 – approved by Google Play, held (managed publishing) |
| Rider app (Android) | 1.0.0 – approved by Google Play, held |

**What "go-live" means here:** switching the pilot zone on and publishing both apps (FF-TECH-001 §5.2). The production deployment was done on 25-Feb with the zone off, which keeps go-live a separate business decision.

## 2. Gate 10 Conditions – Closure
| # | Condition (FF-USO-001 §2) | Closure [SIMULATED calendar] | Status |
|---|---|---|---|
| C1 | Decide D-16; configure; re-run UAT-43 | **D-16 option A** (FoodFlow pays the restaurant for grace-period cancellations after acceptance, during the pilot), decided by the learner as Sponsor; `cancel.grace_cost_bearer = FOODFLOW`; UAT-43 passed 25-Feb 11:30 with Priya | Closed |
| C2 | Decide D-14; update the Finance procedure; re-run UAT-36 | **D-14 option A** (deduct only the variance after acknowledgement; never block the whole payout); new rule BRU-49; procedure FF-BUM-001 §6.3; UAT-36 passed 25-Feb 11:45 | Closed |
| C3 | Decide OI-02 | **Option A** – accept Home p90 2.2 s for the pilot; monitor (alert A-08); fix in hypercare | Closed |
| C4 | Accept the residual risks (FF-UCR-001 §8) | Accepted with the Gate 10 approval | Closed |
| C5 | Deferred UAT defects in the hypercare plan | UDEF-06, 07, 08 in the hypercare backlog | Closed |

UAT result after the re-runs: **46 of 46 cases passed** [SIMULATED].

## 3. Go / No-Go Criteria
| # | Criterion | Evidence | Result |
|---|---|---|---|
| GN-1 | Gate 10 approved and all its conditions closed | §2 | ✅ |
| GN-2 | No blocking item open in the deployment readiness checklist | FF-DRC-001: 0 blocking, 3 non-blocking | ✅ |
| GN-3 | Production readiness: no 🔴 dimension | FF-PRA-001: 7 🟢, 4 🟡 (all owned) | ✅ |
| GN-4 | Integrations and live payment verified in production | FF-IVC-001, FF-PGV-001 | ✅ (PG-17 settlement report due 26-Feb 09:00) |
| GN-5 | Launch readiness criteria LRC-01..05 met | FF-DRC-001 §G | ✅ |
| GN-6 | Rollback plan rehearsed; decision owners named | FF-TECH-001 §5.3 | ✅ |
| GN-7 | Hypercare rota and escalation in place | FF-KTP-001 §5 | ✅ |
| GN-8 | Handover accepted (hosting, code) | FF-HIH-001, FF-SCH-001 | ✅ |
| GN-9 | Business users trained; manual issued | FF-KTP-001 KT-01..03, FF-BUM-001 | ✅ |

## 4. Go-Live Day Plan (26-Feb)
| Time | Step | Stop condition |
|---|---|---|
| 09:00 | Settlement report check (PG-17); production health check | Payments mismatch → hold |
| 10:00 | Restaurants online; tablet "screen awake" check; last 3 restaurants trained | Restaurant not ready → that store stays paused; launch continues |
| 10:30 | Publish apps | Store problem → hold until fixed |
| **11:00** | **Zone on – go-live** | – |
| 11:00–13:00 | War room; first 20 orders reviewed one by one | Any rollback trigger (FF-TECH-001 §5.3) |
| 18:00 | Day-1 review with Sponsor | – |

## 5. Risks Accepted by Approving
| Risk | Owner | Watch |
|---|---|---|
| Home p90 2.2 s on low-end phones (DEF-018) | CTO | Alert A-08 |
| No external penetration test (R-23) | Sponsor | Before city 2 |
| Restaurant alert depends on screen-wake support (R-26) | Ops | Tablet check; alert A-01 |
| 7 known minor or cosmetic issues (FF-RN-001 §5) | PO | Hypercare backlog |
| First payouts (restaurants 03-Mar, riders 01-Mar) not yet run for real | Finance | BA + Finance review together |
| D-16 cost borne by FoodFlow for the pilot | Finance | Weekly cost report; review after 4 weeks |
| Contract developers leave on 26-Feb **[ASSUMPTION]** | CTO | **D-18 below** |
| Simulated tax approvals (DQ-20, TBD-01) | – | Must be confirmed by a real tax advisor before any real use of this case |

## 6. Additional Decision Requested with Gate 11
| ID | Decision | Options | Recommendation |
|---|---|---|---|
| **D-18** | Keep one contract developer through hypercare (26-Feb – 05-Mar) | **A** Keep the developer who wrote dispatch (about one developer-week from contingency, ≈ ₹0.11 L **[ASSUMPTION – Finance to confirm]**). **B** Release both; in-house team only, with a paid 2-hour on-call call arrangement. **C** Release both, no arrangement | **A** – week 1 is when production surprises appear; KT-04 had only one hotfix rehearsal |

## 7. Go/No-Go Meeting – 25-Feb 16:00 [SIMULATED]
| Lead (fictional) | Statement |
|---|---|
| Neha Kapoor, CTO | "Deployed and verified. Rollback rehearsed. I'd like D-18." – **Go** |
| Rahul Verma, QA | "Every fix retested; smoke clean on production." – **Go** |
| Vikram Singh, Ops | "27 restaurants, 42 riders. Three restaurants trained tomorrow morning; they stay paused until then." – **Go** |
| Priya Nair, Finance | "Live payment and refund work; procedures for D-14 and D-16 are in place. I'll check the settlement report at 09:00." – **Go** |
| Meera Joshi, Support | "Team trained; scripts ready." – **Go** |
| Karan Malhotra, PM | "Plan and rota issued." – **Go** |
| Ayush Dubey, BA | "All Gate 10 conditions closed and traceable. One gap found in handover (TBD-02) and closed. Recommend Go, with D-18." – **Go** |

**Recommendation to the Sponsor: GO** for 26-Feb 11:00, with D-18 option A.

## 8. Formal Decision (Gate 11)
| Field | Value |
|---|---|
| Decision | **GO** – public launch of the Indore pilot zone on Fri 26-Feb-2027 11:00; handover to the business accepted; FF-BRC-001 v1.5 and FF-SRS-001 v1.2 approved |
| Decided by | Arjun Rao, Sponsor (fictional) – learner on the Sponsor's behalf |
| D-18 | **Option A accepted** – keep the contract developer who wrote dispatch through hypercare (26-Feb – 05-Mar), ≈ ₹0.11 L from contingency *[ASSUMPTION – Finance to confirm]* |
| Date | 15-Dec-2026 (project calendar: 25-Feb-2027, 17:00) |
| Signature | Not applicable – simulated case study; no signature is collected or reproduced |
