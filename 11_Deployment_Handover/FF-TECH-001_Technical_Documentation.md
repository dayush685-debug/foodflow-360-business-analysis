# Technical Documentation – FoodFlow R1.0 (Handover Pack)

| Document Control | |
|---|---|
| Document ID | FF-TECH-001 |
| Version | 1.2 – deep-audit corrections, 24-Dec-2026: 44th parameter (QI-37). Before that: v1.1 – §9 updated and §10 hypercare incident notes added in Phase 12 (pending Gate 12). v1.0 approved at Gate 11 |
| Owner | Neha Kapoor, CTO (fictional) – technical content; Ayush Dubey, BA – structure, business configuration, alerts, platform notes |
| Reviewers | Rahul Verma (QA), Vikram Singh (Ops), Priya Nair (Finance) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: 25-Feb-2027) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |

> ⚠ **[SIMULATED SYSTEM]** The system described here does not exist. The document shows what a BA-led technical handover pack contains and how it connects to the requirements. Deep engineering material (code-level design, API reference) would live in the repositories (FF-SCH-001) and is not invented here.

## 1. Purpose and Document Map
This pack lets the BAU team **run, support, change and explain** R1.0 without the project team. It is an index plus the operational parts that the business depends on.

| Need | Where |
|---|---|
| What the system must do | FF-SRS-001, FF-FRD-001, FF-NFRD-001, FF-US-001, FF-AC-001 v1.5 |
| Business rules and their parameters | FF-BRC-001 v1.5; §6 below |
| Why it was built this way | FF-BRD-001, decision log (tracker), FF-DCL-001, FF-RCD-001 |
| Screens and behaviour | FF-UX-001..005 |
| How it was tested | FF-TST-001, FF-TC-001, FF-RTT-001, FF-TER-001, FF-UCR-001 |
| Code, API reference, build | Repositories (FF-SCH-001) – `/docs` |
| Infrastructure and recovery | FF-HIH-001; repository runbooks |
| How business users work with it | FF-BUM-001 |

## 2. System Overview
```mermaid
flowchart LR
  CA[Customer app - Android] --> API
  RA[Rider app - Android] --> API
  RD[Restaurant dashboard - web] --> API
  AP[Admin panel - web] --> API
  subgraph Backend [Backend services - India region]
    API[API layer + auth] --> ORD[Orders and state machine]
    ORD --> PAY[Payments and refunds]
    ORD --> DSP[Dispatch]
    ORD --> FIN[Finance: statements, invoices, reconciliation]
    ORD --> EVT[Event log and KPIs]
    API --> CFG[Configuration and audit]
    ORD --> NOT[Notifications]
  end
  PAY <--> PG[(Payment gateway)]
  DSP <--> MAPS[(Maps)]
  NOT --> SMS[(SMS - DLT)]
  NOT --> FCM[(Push - FCM)]
  FIN --> BANK[(Bank payout file - manual upload)]
```
Logical view (as in FF-SRS-001 §2.1). The order **state machine** (FF-SRS-001 §6) is the heart of the system: every order event, timer and refund rule hangs off a state change.

## 3. Environments
Dev → QA → UAT → Staging → Production; details and data rules in FF-HIH-001 §3. **Rule:** production configuration values are changed only through the admin panel with audit (US-059), never by direct database edits.

## 4. Release Channels and Platforms
### 4.1 Google Play (customer and rider apps)
| Topic | What it means for FoodFlow | Status / action |
|---|---|---|
| Developer account type | Company apps should be published from an **organisation** account in the company's name. Google requires organisation details for verification, including a D-U-N-S number **[PUBLIC-UNVERIFIED – check current Play Console rules]** | Done (FF-DRC-001 F1) |
| Testing requirement for new accounts | Google has introduced closed-testing requirements before production access for some **new personal** accounts (reported as a minimum number of testers over 14 days) **[PUBLIC-UNVERIFIED]**. Another reason to use an organisation account and to start early | Internal/closed testing used from W9 (R-06) |
| Review time | New apps and sensitive permissions (background location) can take days to review **[PUBLIC-UNVERIFIED]**. A review cannot be scheduled for launch day | Submitted 19-Feb (RC2.1) and 23-Feb (rider RC2.2); both approved before go-live [SIMULATED] |
| Managed publishing | Lets an approved version be held and published at a chosen moment, which separates *approval* from *release* | Both apps held; published at go-live |
| Staged rollout | Releases can go to a percentage of users first | Not needed for the launch (zone-limited pilot). **Used for all later updates**: 20 % → 100 % over 2 days |
| Policy items | Privacy policy URL, data-safety form, background-location declaration for the rider app, target API level (NFR-COMP-03, CR-09) | Done |
| App signing | Play App Signing; the upload key is held in the company vault. Losing it delays updates | Done (FF-SCH-001 C9) |

### 4.2 Apple App Store
Not in R1.0 (D-02: Android-first; about 11 % iPhone users in the synthetic survey). When iOS is added, plan for:
- an Apple Developer Program organisation account (also D-U-N-S based **[PUBLIC-UNVERIFIED]**);
- TestFlight for beta testing;
- App Review time in the release plan;
- background-location justification for the rider app.

The cross-platform codebase (FF-SCH-001) reduces the build effort, **not** the testing or store effort.

### 4.3 Cloud hosting
Managed cloud in an India region (SRS §2.4), chosen by the CTO. What the business needs to know:
- who owns the account (FF-HIH-001 H-01);
- what it costs (H-20);
- how fast it recovers (RPO 1 h, RTO 4 h);
- where the data sits (India region).

Managed services (database, storage, secrets) are preferred over self-run servers because FoodFlow has no dedicated operations engineer.

### 4.4 GitHub / GitLab
See FF-SCH-001 §1. Either is fine if the company owns it, contractors' access ends, and the release branch is protected.

### 4.5 Production deployment
**Deployment ≠ release.**
- **Deployment** is putting the new version on production servers.
- **Release (go-live)** is letting real users use it.

FoodFlow deploys on 25-Feb with the pilot zone switched off (configuration flag `zone.indore.live = false`). It verifies the deployment with internal accounts and releases on 26-Feb by switching the zone on and publishing the held apps. This makes the go-live decision a **business decision at a known moment**, not a side effect of a technical step.

## 5. Deployment Runbook (R1.0)
### 5.1 Deployment – Thu 25-Feb [SIMULATED execution]
| Time | Step | Who | Check |
|---|---|---|---|
| 09:30 | Sponsor decisions D-14, D-16, OI-02 recorded | Sponsor, BA | Decision log |
| 10:30–11:45 | Configure grace cost bearer; Finance procedure for COD variance; re-run UAT-43 and UAT-36 in staging | CTO, Finance, QA | Both passed |
| 12:00 | Change ticket approved; production backup taken (restore point) | CTO | Backup ID logged |
| 13:00 | Pipeline deploys v1.0.0 backend + web to production; migrations run (additive only) | CTO | Health checks green |
| 13:30 | Load approved configuration; maker-checker by Ops + Finance | Ops, Finance | Matches §6 |
| 14:00–15:30 | Integration checks and production smoke with internal accounts (FF-IVC-001 §3, FF-PGV-001 §4) | QA, BA, Finance | All passed |
| 16:00 | Go/no-go meeting → recommendation to the Sponsor (FF-GLA-001) | All leads | Recommendation: Go |

### 5.2 Release (go-live) – Fri 26-Feb [PLANNED – only after Gate 11]
| Time | Step | Who |
|---|---|---|
| 09:00 | Settlement report check (PG-17); health check; on-call in place | Finance, CTO |
| 10:00 | Restaurants online on their tablets; Ops checks each tablet's "screen awake" indicator | Ops |
| 10:30 | Publish both apps from managed publishing | CTO |
| 11:00 | Switch `zone.indore.live = true` (audit-logged) → **go-live** | CTO with Ops |
| 11:00–13:00 | War room: Ops board, alerts, first 20 orders reviewed one by one | All leads |
| 18:00 | Day-1 review; decide whether to keep or adjust any parameter | Sponsor, Ops |

### 5.3 Rollback plan
| Trigger (any one) | Decision owner |
|---|---|
| Payments taken without orders, or duplicate charges | CTO decides immediately; informs Sponsor |
| > 20 % of orders failing at any state for 15 min | CTO + Ops |
| Personal-data exposure | CTO decides immediately; Legal informed |
| Restaurant alerts not working at > 2 restaurants | Ops + CTO |

| Option | When | Steps | Time |
|---|---|---|---|
| **R1 – Pause** (preferred) | Problem with a workaround or a quick fix | Switch zone off ("We're not delivering right now"); finish open orders; fix; switch on | Minutes |
| **R2 – Roll back** | Release defect without a quick fix | Zone off → finish or cancel open orders with refunds → redeploy previous build → restore config → smoke → zone on | ≈ 30 min (rehearsed in 18 min) |
| **R3 – Restore data** | Data corruption | As R2, plus restore from the restore point; reconcile payments with the gateway report | ≤ 4 h (RTO) |

Mobile apps cannot be "rolled back" in a store. A bad app version is fixed by a new version with a staged rollout. Server-side checks (e.g., minimum supported version) can block a broken version.

## 6. Configuration Parameters at Launch
Generated from FF-BRC-001 (rules catalogue). Values are set through the admin panel (US-055) by the role named in BRC §3 and are audit-logged (US-059).

<!-- PARAMS:START -->
| Rule | Name | Parameter | Launch value | Owner (BRC) |
|---|---|---|---|---|
| BRU-02 | Minimum order value | `order.min_value` | ₹99 | Finance |
| BRU-03 | Deliverability | `zone.polygon` | see rule | Ops |
| BRU-03 | Deliverability | `restaurant.delivery_radius_km` | 5 | Ops |
| BRU-04 | Delivery fee slabs | `fee.delivery_slabs` | ≤3 km ₹20; 3–5 km ₹30 | Finance |
| BRU-05 | Platform fee | `fee.platform` | ₹5 | Finance |
| BRU-07 | Prep extension | `order.prep_extension_max_min` | 10 | Ops |
| BRU-08 | Acceptance timeout | `order.accept_timeout_sec` | 180 | Ops |
| BRU-09 | Pause auto-resume | `store.max_pause_min` | 120 | Ops |
| BRU-10 | Restaurant cancellation penalty | `restaurant.cancel_threshold_week` | 3 | Ops + Finance |
| BRU-10 | Restaurant cancellation penalty | `restaurant.cancel_penalty` | ₹0 in pilot – TBD-02 closed 25-Feb | Ops + Finance |
| BRU-11 | Acceptance-rate review | `restaurant.min_accept_rate` | 80% | Ops |
| BRU-12 | Eligible rider | `rider.offline_after_sec` *(added 24-Dec-2026; agreed in DQ-23 but missing here)* | 45 | Ops |
| BRU-13 | Offer timeout | `dispatch.offer_timeout_sec` | 30 | Ops |
| BRU-15 | Dispatch timing | `dispatch.buffer_min` | 2 | Ops |
| BRU-16 | "Nearest" definition | `maps.fallback_road_factor` | 1.4 | CTO + Ops |
| BRU-17 | Ops escalation | `dispatch.escalate_after_min` | 5 | Ops |
| BRU-19 | Delivery proof | `delivery.otp_length` | 4 | Ops |
| BRU-19 | Delivery proof | `delivery.otp_max_attempts` | 3 | Ops |
| BRU-22 | Grace-period cancellation | `order.cancel_grace_sec` | 60 | Finance |
| BRU-22 | Grace-period cancellation | `cancel.grace_cost_bearer` | FOODFLOW | Finance |
| BRU-25 | No rider found | `dispatch.ready_no_rider_cancel_min` | 15 | Finance + Ops |
| BRU-28 | Item-level complaint | `refund.cs_limit` | ₹300 | Finance + CS |
| BRU-28 | Item-level complaint | `issue.report_window_h` | 24 | Finance + CS |
| BRU-30 | COD cap | `cod.max_order_value` | ₹800 | Finance |
| BRU-31 | COD refusal | `cod.refusals_to_disable` | 1 | Finance + CS |
| BRU-32 | Rider cash limit | `cod.rider_cash_limit` | ₹2,000 | Finance |
| BRU-35 | Pricing change notice | `pricing.notice_days` | 15 | Finance + Legal |
| BRU-36 | Rating eligibility | `rating.window_h` | 48 | Product |
| BRU-36 | Rating eligibility | `rating.min_count_display` | 10 | Product |
| BRU-38 | Promo code | `promo.daily_budget` | n/a – promo codes are R1.1 | Finance + Marketing |
| BRU-39 | Payout cycles | `payout.restaurant_schedule` | see rule | Finance |
| BRU-39 | Payout cycles | `payout.rider_schedule` | see rule | Finance |
| BRU-41 | Customer unreachable | `delivery.unreachable_wait_min` | 10 | Ops + Legal |
| BRU-42 | OTP rules | `otp.ttl_sec` | 300 | CTO |
| BRU-42 | OTP rules | `otp.max_attempts` | 5 | CTO |
| BRU-42 | OTP rules | `otp.lock_min` | 15 | CTO |
| BRU-43 | Session lifetime | `session.*` | see rule | CTO |
| BRU-44 | ETA | `eta.handover_buffer_min` | 3 | Ops |
| BRU-44 | ETA | `eta.notify_slip_min` | 10 | Ops |
| BRU-44 | ETA | `eta.recalc_interval_sec` | 120 | Ops |
| BRU-45 | Bill computation | `tax.rate_table` | 5 % / 18 % – TBD-01 closed 23-Feb | Finance |
| BRU-47 | Refund failure fallback | `refund.max_auto_retries` | 3 | Finance |
| BRU-47 | Refund failure fallback | `refund.manual_sla_days` | 3 | Finance |
| BRU-48 | Last-order buffer | `store.last_order_buffer_min` | 20 | Ops |

**44 parameters** from 32 rules (43 were checked at go-live). Rules without a parameter (17: BRU-01, BRU-06, BRU-14, BRU-18, BRU-20, BRU-21, BRU-23, BRU-24, BRU-26, BRU-27, BRU-29, BRU-33, BRU-34, BRU-37, BRU-40, BRU-46, BRU-49) are fixed policy, process or computation rules. Also set at launch: the release switch `zone.indore.live` (operational flag, not a business rule). TBD values were closed at go-live (FF-SRS-001 v1.2 §9) [SIMULATED decisions].
<!-- PARAMS:END -->

## 7. Monitoring and Business Alerts
Technical monitoring (uptime, errors, latency) is standard. The BA added **business alerts**: conditions where the system is "up" but the business is failing.

| ID | Alert | Threshold | Who acts | First action |
|---|---|---|---|---|
| A-01 | Orders not accepted | ≥ 3 orders auto-cancelled at one restaurant in 1 h | Ops | Call the restaurant; check tablet; pause the store |
| A-02 | Payment failure rate | > 10 % of attempts in 15 min | CTO + Finance | Check gateway status; consider COD-only message (PG-21) |
| A-03 | Webhook delay | Confirmation > 30 s for 5 orders in a row | CTO | Check gateway; pending-order job (NFR-REL-04) |
| A-04 | No rider | ≥ 3 orders with no rider for 5 min | Ops | Call riders; manual assignment |
| A-05 | Offer delivery | Offer p95 > 3 s over 15 min (NFR-PERF-04) | CTO | Check FCM; tell Ops to assign manually |
| A-06 | Stuck orders | Any order in one state > 60 min | Ops | Investigate; cancel or complete with cause |
| A-07 | Refund failures | ≥ 3 refunds in the Finance queue in a day | Finance | Process by bank/UPI (BRU-47) |
| A-08 | Home load | Real-user p90 > 2.5 s for 1 h (OI-02 watch) | CTO | Prioritise the API fix |

## 8. Production Incident Levels and Escalation (hypercare)
| Level | Example | Response | Escalate to |
|---|---|---|---|
| Sev 1 | Ordering or payment down; money wrong; data exposed | Immediately; war room | CTO + Sponsor within 15 min |
| Sev 2 | One function failing with a workaround (e.g. manual assignment) | Within 30 min | CTO, Ops lead |
| Sev 3 | Minor issue | Same day | Hypercare backlog |
| Sev 4 | Cosmetic | Backlog | PO |

Phone numbers and the vendor escalation list are held in the escalation sheet (not reproduced here). Formal SLAs follow in Phase 12.

## 9. Known Technical Limitations at Launch
- ~~Home screen p90 2.2 s on low-end phones (DEF-018)~~ – fixed 02-Mar, p90 1.8 s *(v1.1)*.
- No second SMS provider (IF-03); no paid push support (FF-IVC-001 §4).
- Bank payouts are a manual file upload with maker-checker (D-15 simplification).
- Restaurant alert depends on the browser keeping the screen awake (UDEF-01 fix; R-26).
- No external penetration test (R-23, accepted for the pilot).

## 10. Hypercare Incident Notes (v1.1) [SIMULATED]
Added as promised in FF-KTP-001 §6: three lines per Sev 1–2 incident, so the knowledge is not only in people's heads. Full records in FF-ISR-001.

| Ticket | Symptom | Cause | Fix / what to do next time |
|---|---|---|---|
| TKT-001 (Sev 2) | Restaurant order alert stopped; orders auto-cancelled | Tablet battery saver overrides the dashboard keep-awake | Turn off battery optimisation for the browser at onboarding (FF-BUM-001 §3.1); check first when A-01 fires |
| TKT-003 (Sev 2) | A-04 no-rider alerts at dinner peak | Too few riders online 19:00–21:00 | Not a software fault. Ops manual dispatch; A-09 now warns earlier |
| TKT-005 (Sev 1) | Payment confirmations delayed 25 min | Gateway webhook incident | Pending-order job resolves within 15 min; show COD message (PG-21); open vendor ticket; do **not** retry payments manually |
| TKT-009 (Sev 1) | API down 4 min at peak | DB connection pool still at staging size | Pool size set by configuration; new alert at 80 % pool use; compare production config with the release checklist (MB-04) |
| TKT-017 (Sev 2) | OTP SMS slow on one network | SMS provider route congestion | Ask provider to switch route; A-10 now alerts; second provider being assessed (MB-08) |

