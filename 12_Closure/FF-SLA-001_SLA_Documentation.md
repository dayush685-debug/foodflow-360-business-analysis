# Service Level Agreement (SLA) Documentation – FoodFlow Pilot

| Document Control | |
|---|---|
| Document ID | FF-SLA-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: no live chat (QI-36). Before that: v1.0 – Approved at Gate 12 |
| Owner | Ayush Dubey, Business Analyst, with Neha Kapoor, CTO (fictional) |
| Reviewers | Vikram Singh (Ops), Priya Nair (Finance), Meera Joshi (Support), Legal advisor – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: 05-Mar-2027) |
| Status | **Approved – Gate 12** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Related | FF-NFRD-001 (NFR-AVL, NFR-REC, NFR-OBS), FF-TECH-001 §8, FF-ISR-001, FF-PLM-001, FF-BRC-001 v1.5 |

> **[ACTUAL] BA work · [SIMULATED] context.** The service levels, definitions and measurement rules are the BA's own design. The organisation, vendors and the hypercare performance in §7 are simulated. Vendor terms in §5 are **[ASSUMPTION]** placeholders: the real contracts must be read before relying on them.

## 1. Why Three Kinds of Agreement
FoodFlow makes promises in three directions. Mixing them up is a common mistake: an internal team cannot be "penalised" like a vendor, and a promise to riders is a business rule, not an IT target.

| Kind | Between | Purpose | Section |
|---|---|---|---|
| **Internal service levels (OLA)** | Tech team ↔ FoodFlow business (Ops, Finance, Support) | How fast problems are answered and fixed | §3 |
| **Partner and customer service commitments** | FoodFlow ↔ restaurants, riders, customers | What partners can rely on (payouts, refunds, support hours) | §4 |
| **Vendor SLAs** | FoodFlow ↔ cloud, payment gateway, SMS, maps providers | What FoodFlow can claim when a supplier fails | §5 |

## 2. Service Scope and Hours
| Item | Value | Source |
|---|---|---|
| Service | Customer app (Android), rider app (Android), restaurant dashboard (web), admin console, backend and integrations | FF-SCOPE-001 |
| Operating hours | 10:00–01:00 IST, 7 days | NFR-AVL-01 |
| Availability target | **≥ 99.5 % per calendar month within operating hours** (≈ 2 h 15 min allowed downtime per month) | NFR-AVL-01 |
| Planned maintenance | Outside operating hours only, with 24 h notice to restaurants | NFR-AVL-02 |
| Data recovery | RPO ≤ 1 h; RTO ≤ 4 h | NFR-REC-01 |
| Monitoring | On-call alerted within 5 min of a threshold breach | NFR-OBS-01 |

**How availability is measured:** synthetic checks every minute on order placement, restaurant dashboard and rider offer endpoints. A minute counts as down if two consecutive checks fail on any of the three. **Excluded:** announced maintenance outside operating hours; outages caused only by a vendor *where FoodFlow's fallback worked* (for example, COD offered during a gateway outage). Vendor outages without a working fallback **count** – customers do not care whose fault it was.

## 3. Internal Service Levels (Tech Team → Business)
Severity levels are the ones already used in hypercare (FF-TECH-001 §8).

| Severity | Definition | Examples | First response | Restore / workaround | Permanent fix | Update frequency |
|---|---|---|---|---|---|---|
| **Sev 1** | Ordering, payment or dispatch down; money wrong; personal data exposed | Payment confirmations stuck (TKT-005); API down (TKT-009) | **15 min**, 24 × 7 during operating hours | **4 h** | Root-cause report in 2 working days | Every 30 min |
| **Sev 2** | One function failing for many users, workaround exists | Restaurant alerts not ringing (TKT-001); OTP delay (TKT-017) | **30 min** | **24 h** | Next planned release | Every 2 h |
| **Sev 3** | Limited impact; process can continue | Payout line rejected (TKT-011) | **4 h** (operating hours) | **72 h** | Next planned release | Daily |
| **Sev 4** | Cosmetic, question or feature request | Typo; "₹45.0" | **1 business day** | – | Backlog; prioritised by the PO | On change |

**Rules:**
- Severity is set by **business impact**, not by how hard the fix is. Any ticket touching money or personal data is at least Sev 2 until proven otherwise.
- The clock starts when the alert fires or the ticket is logged, not when someone notices.
- A Sev 1 or Sev 2 resolved by a workaround stays open until the permanent fix is planned.
- **Escalation:** Sev 1 → CTO and Sponsor within 15 min; Sev 2 not restored in 8 h → CTO; any SLA miss → reviewed at the weekly business review.

## 4. Partner and Customer Service Commitments
These are **business rules** already approved in the rules catalogue. They are restated here because they are what partners experience as the "service level".

| Commitment | Target | Rule / source | Measure | Owner |
|---|---|---|---|---|
| Customer refund – prepaid, automatic cases | Initiated immediately; credited per bank timeline (typically 5–7 working days [ASSUMPTION]) | BRU-20–27, BRU-47 | Refund initiation time from order event | Finance |
| Customer refund – Support decision | Decision within 24 h of complaint | BRU-28 | Complaint → decision time | Support |
| Customer support hours | Same as operating hours, by help form and call-back (no live chat in R1.0) | FF-BUM-001 §2, §7 | First call-back within the Sev 3 response time (4 h) | Support |
| Rider payout | Every Monday and Thursday | D-08, BRU-39 | Payout file uploaded by 12:00 on payout day | Finance |
| Rider COD shortfall | Only the acknowledged shortfall is deducted; payout never blocked in full | BRU-49 (D-14) | Disputes resolved before the next payout | Finance + Ops |
| Restaurant payout | Weekly; twice weekly if CHG-05 is switched on | BRU (payout schedule), CHG-05 | Statement + transfer by Wednesday 12:00 | Finance |
| Restaurant grace-period cancellations | Restaurant paid in full | BRU-22 (D-16) | Included in weekly statement | Finance |
| Planned maintenance notice | 24 h before, outside operating hours | NFR-AVL-02 | Notices sent vs maintenance done | CTO + Ops |

**No service credits in the pilot.** Partner agreements (signed by the legal advisor before launch [SIMULATED]) promise the timings above but no compensation for misses. A late-delivery compensation rule for customers does not exist yet (**D-19**).

## 5. Vendor SLAs [ASSUMPTION – verify against the actual contracts]
| Vendor type | What to check in the contract | What FoodFlow does when it fails | Gap |
|---|---|---|---|
| Cloud hosting | Monthly uptime commitment and service-credit table; support plan response times | Multi-zone deployment; restore from backup (RTO 4 h) | Service credits rarely cover business loss |
| Payment gateway | Uptime, settlement timeline (T+1/T+2), refund processing time, incident notification | COD-available message (PG-21); pending-order job (NFR-REL-04) | **Single gateway**; incident report requested after TKT-005 |
| SMS provider (DLT) | Delivery rate, latency, route failover | OTP resend after 30 s; ask for route switch (A-10) | **No second provider** (IF-03); TKT-017 |
| Maps provider | Quota, rate limits, price changes | Quota alerts (NFR-COST-01); fallback ETA | Cost grows with orders |
| Push notifications | Usually no commercial SLA on free tiers [PUBLIC-UNVERIFIED] | Ops assigns manually if offers are slow (A-05) | No paid support |

**Rule for the BA:** FoodFlow's own availability promise cannot be stronger than the weakest vendor it depends on, **unless** a fallback exists. That is why the payment and SMS gaps above are on the maintenance plan (FF-MNT-001 §6).

## 6. Reporting
| Report | Frequency | Content | Audience |
|---|---|---|---|
| SLA summary | Weekly in BAU (daily during hypercare) | Tickets by severity, response and fix SLA met, misses with reasons | Ops, CTO, PO |
| Availability report | Monthly | Uptime % vs 99.5 %; each outage with cause and minutes | Sponsor |
| Partner commitments | Monthly | Payouts on time, refund decision times, maintenance notices | Finance, Ops |

## 7. Hypercare Performance Against This SLA [SIMULATED]
From FF-ISR-001 (25 tickets, 26-Feb to 05-Mar):

| Measure | Result |
|---|---|
| First response within SLA | 24 of 25 |
| Restored / resolved within SLA (Sev 1–3 with a fix target) | 13 of 13 |
| Miss | TKT-019 – answered in 5 h against 4 h. Cause: no business rule for late-delivery compensation, so Support waited for a decision (D-19) |
| Availability, first 7 days | 99.94 % in operating hours (one 4-min outage, TKT-009) |
| Rider payout 01-Mar and restaurant payout 03-Mar | On time; one bank line rejected and paid the next day (TKT-011) |

## 8. Review
The SLA is reviewed at week 4 together with the KPI recalibration (FF-PLM-001 §5), and before any second city. Owner after closure: **Product Owner** with the CTO.
