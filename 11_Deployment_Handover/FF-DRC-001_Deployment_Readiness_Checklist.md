# Deployment Readiness Checklist – FoodFlow R1.0

| Document Control | |
|---|---|
| Document ID | FF-DRC-001 |
| Version | 1.0 – Submitted for Gate 11 |
| Owner | Karan Malhotra, PM, with Ayush Dubey, BA (fictional PM) |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA), Vikram Singh (Ops), Priya Nair (Finance) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: status as at 25-Feb-2027, 16:00 – go/no-go meeting) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |

> ⚠ **[SIMULATED] – NO DEPLOYMENT HAS TAKEN PLACE.** FoodFlow software does not exist. Every "Done" below is an illustrative status in a training scenario, not a record of real work. The checklist **structure** is real BA/PM work and can be reused.

**How to read it:** one line per check, each with the evidence a reviewer would open. Status values: **Done** · **Open – non-blocking** (has an owner and date; does not stop go-live) · **Open – blocking** · **n/a**. A deployment is ready only when **no blocking item is open**.

## A. Release Content and Code
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| A1 | Release candidate frozen and tagged: backend + web **RC2.3 → v1.0.0**; customer app 1.0.0 (RC2.1 client); rider app 1.0.0 (RC2.2 client) | Repository tags (FF-SCH-001 §3) | CTO | Done |
| A2 | Code freeze respected since 22-Feb: only PO + CTO-approved UAT fixes merged | FF-UDL-001 (5 fixes, all approved) | CTO | Done |
| A3 | No open S1/S2 system defect; no open Critical/Major UAT defect | FF-DR-001, FF-UDL-001 | QA | Done |
| A4 | Deferred defects listed with workaround in release notes | FF-RN-001 §5 | BA | Done |
| A5 | Release notes approved | FF-RN-001 | BA, PM | Done |

## B. Testing and Sign-Off
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| B1 | Gate 9 approved (conditional go to UAT) | Tracker G9 | Sponsor | Done |
| B2 | Gate 10 approved (conditional UAT sign-off) | FF-USO-001 §4 | Sponsor | Done |
| B3 | UAT condition C1 – D-16 decided (option A), configured, **UAT-43 re-run passed** 25-Feb 11:30 | FF-DCL-001 DQ-21; FF-GLA-001 §2 | Sponsor, Finance, QA | Done |
| B4 | UAT condition C2 – D-14 decided (option A), Finance payout procedure updated (BRU-49), **UAT-36 re-run passed** 25-Feb 11:45 | FF-BRC-001 v1.5; FF-BUM-001 §6.3 | Sponsor, Finance, QA | Done |
| B5 | UAT condition C3 – OI-02 decided (option A: accept Home p90 2.2 s for the pilot, fix in hypercare) | Decision log; FF-RN-001 §5 | Sponsor, CTO | Done |
| B6 | Full smoke (RG-01..10) passed on RC2.3 in staging | FF-RGC-001 | QA | Done |
| B7 | AC-039-05 (from UAT) added as a system regression case | – | QA | **Open – non-blocking** (hypercare week 1; UAT-12 covers it now) |

## C. Production Environment
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| C1 | Production provisioned in the India region, from infrastructure scripts (same as staging) | FF-HIH-001 §2 | CTO | Done |
| C2 | Database backups and point-in-time recovery on; **restore drill** in staging met RPO ≤ 1 h / RTO ≤ 4 h (NFR-REC-01): restored in 2 h 10 min | FF-HIH-001 §5 | CTO | Done |
| C3 | TLS certificates installed with auto-renewal; DNS records live | FF-HIH-001 §4 | CTO | Done |
| C4 | Monitoring, logs and **business alerts** configured and routed to the on-call phone | FF-TECH-001 §7 | CTO, Ops | Done |
| C5 | Secrets in the secret manager; none in code or CI logs (scan clean) | FF-SCH-001 C7 | CTO | Done |
| C6 | Cloud budget alert at ₹40,000/month per environment (FF-BUDGET-001) | Billing console | CTO, Finance | Done |

## D. Data and Configuration
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| D1 | Production holds **no test data**; test accounts only where flagged as internal | Data check script output | CTO, QA | Done |
| D2 | Approved configuration loaded and peer-checked against the rules catalogue: tax table (TBD-01), fee slabs, platform fee, COD cap ₹800, rider cash limit ₹2,000, timers, grace cost bearer = FoodFlow. **Finding:** the restaurant penalty amount (TBD-02, due Week 6) had never been decided. Ops + Finance set ₹0 for the pilot on 25-Feb [SIMULATED]; SRS TBD log updated (v1.2) | FF-TECH-001 §6 (parameter list) | Ops + Finance (maker-checker) | Done |
| D3 | Pilot zone polygon (Indore) loaded and checked on the map by Ops | Ops screenshot | Ops | Done |
| D4 | Restaurants loaded with verified documents and menus (LRC-01: ≥ 25) – **27 verified** | Admin report | Ops | Done |
| D5 | Riders verified and oriented (LRC-02: ≥ 40) – **42** | Admin report | Ops | Done |
| D6 | Database migrations rehearsed in staging; reversible or with a restore point | FF-TECH-001 §5 | CTO | Done |

## E. Integrations (detail in FF-IVC-001 and FF-PGV-001)
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| E1 | Payment gateway **live** mode, webhooks verified, ₹10 live payment and refund done (LRC-03) | FF-PGV-001 | Finance, CTO | Done |
| E2 | SMS: DLT sender ID and templates approved, **including the Android app hash** (DQ-10) | FF-IVC-001 IV-03 | CTO | Done |
| E3 | Maps production key, restricted to FoodFlow apps and servers; quota and billing alert set | FF-IVC-001 IV-02 | CTO | Done |
| E4 | Push (FCM) production project; offer push at high priority (DEF-017 fix) | FF-IVC-001 IV-04 | CTO | Done |

## F. App Stores
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| F1 | Google Play **organisation** developer account owned by FoodFlow Technologies Pvt Ltd | Play Console | CTO | Done |
| F2 | Store listings, privacy policy URL, data-safety form, content rating – customer and rider apps | Play Console | PM, Legal | Done |
| F3 | Rider app background-location declaration approved (CR-09, C-08) | Play Console | CTO | Done |
| F4 | Customer app 1.0.0 **approved** 22-Feb and held with managed publishing | Play Console | CTO | Done |
| F5 | Rider app 1.0.0 (RC2.2, with landmark fix) **approved** 25-Feb 12:00 and held | Play Console | CTO | Done |
| F6 | Play App Signing on; upload key stored in the company vault with two named custodians | FF-SCH-001 C9 | CTO | Done |
| F7 | Apple App Store | D-02: Android-first; iOS not in R1.0 | – | n/a |

## G. Business Readiness (launch readiness criteria, FF-SUCCESS-001)
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| G1 | LRC-01 restaurants live with complete menus ≥ 25 | D4 | Ops | Done (27) |
| G2 | LRC-02 riders verified and trained ≥ 40 | D5 | Ops | Done (42) |
| G3 | LRC-03 gateway live, test transaction refunded | E1 | Finance | Done |
| G4 | LRC-04 T&Cs, privacy policy, partner agreements legal-reviewed and published; BR-27 compliance checklist signed by the external legal advisor | Legal checklist (CR-01..10) | Finance / Legal | Done – CR-08 (gig-worker social security) recorded as "monitor" (R-19) |
| G5 | LRC-05 support process ready: refund and complaint SOP, trained staff | FF-BUM-001 §7; FF-KTP-001 KT-01 | CS Lead | Done |
| G6 | Hindi quick-reference card printed for rider orientation (UAT DIS-03) | – | Ops | **Open – non-blocking** (due 26-Feb 10:00) |

## H. Operations and Support
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| H1 | Hypercare rota for 26-Feb – 05-Mar: developer, QA, Ops lead and BA named for each shift (10:00–01:00) | FF-KTP-001 §5 | PM | Done |
| H2 | Escalation matrix (who to call for what, with phone numbers) issued to Ops and Support | FF-TECH-001 §8 | PM | Done |
| H3 | Ops guide updated: OTP override, tablet setup, D-14/D-16 procedures | FF-BUM-001 | BA + Ops | Done |
| H4 | Business user training completed (Ops, Support, Finance) | FF-KTP-001 KT-01..03 | BA | Done (25-Feb) |

## I. Security and Privacy
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| I1 | OWASP / MASVS scan on RC2.3: no open High or Critical (NFR-SEC-05) | Scan report | CTO | Done |
| I2 | Admin accounts: named users only, MFA, roles per US-048; no shared logins | Access review | CTO, Ops | Done |
| I3 | External penetration test | R-23: accepted for the pilot; before city 2 | Sponsor | n/a (accepted risk) |
| I4 | Grievance officer name and contact published (DPDP, US-004) | App and website | Legal | Done |

## J. Rollback
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| J1 | Rollback plan written, with triggers, decision owner and steps | FF-TECH-001 §5.3 | CTO | Done |
| J2 | Rollback rehearsed in staging (v1.0.0 → RC2.2) in 18 min | Staging log | CTO | Done |

## K. Communication
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| K1 | Restaurants and riders told the launch time, support number and first-day process | WhatsApp broadcast + calls | Ops | Done |
| K2 | Internal launch-day plan circulated (FF-GLA-001 §4) | Email | PM | Done |
| K3 | UAT participants told what happened to their feedback (UAT action A3) | Messages | BA | **Open – non-blocking** (due 26-Feb) |

## Summary (as at 25-Feb 16:00) [SIMULATED]
| Status | Count |
|---|---|
| Done | 49 |
| Open – non-blocking | 3 (B7, G6, K3) |
| Open – blocking | **0** |
| n/a | 2 (F7, I3) |
| **Total checks** | **54** |

**Readiness verdict:** ready to deploy and ready for the go-live decision. No blocking item is open.
