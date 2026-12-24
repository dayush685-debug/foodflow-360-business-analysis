# Post-Launch Monitoring Plan

| Document Control | |
|---|---|
| Document ID | FF-PLM-001 |
| Version | 1.2 – deep-audit corrections, 24-Dec-2026: week-4 KPI-06 reading (QI-16). Before that: v1.1 thresholds tuned after hypercare week (05-Mar). v1.0 issued 26-Feb 09:00 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Vikram Singh (Ops), Priya Nair (Finance), Meera Joshi (Support) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: v1.0 26-Feb-2027; v1.1 05-Mar-2027) |
| Status | **Approved – Gate 12** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Related | FF-OBJ-001 (KPIs), FF-TECH-001 §7–8 (alerts, incident levels), FF-SLA-001, FF-KPI-001 (week-1 readings), FF-ISR-001 |

> ⚠ **[SIMULATED]** The plan, its thresholds and owners are actual BA work. The launch it monitors and the tuning evidence (FF-ISR-001, FF-KPI-001) are a training scenario.

### Revision History
| Version | Date (calendar) | Change |
|---|---|---|
| 1.0 | 26-Feb-2027 | Issued on launch morning: three monitoring layers, cadence, owners, decision calendar |
| 1.1 | 05-Mar-2027 | A-01 excludes the last 15 min before closing (TKT-021); A-09 rider supply alert added (TKT-003); A-10 OTP delay alert added (TKT-017); hand-over of ownership from the project to BAU (§7) |

## 1. Purpose
The system being up does not mean the business is working. This plan says **what is watched after launch, how often, by whom, and what each reading triggers**, so problems are seen by FoodFlow before customers, restaurants or riders report them. It covers three layers:

| Layer | Question | Examples | Primary owner |
|---|---|---|---|
| 1. Technical health | Is the service running? | Uptime, error rate, latency, queue depth | CTO |
| 2. Business operations | Are orders flowing as the rules intend? | Unaccepted orders, no rider, stuck orders, refund failures | Ops |
| 3. Business outcomes | Are we moving toward the objectives? | KPI-01..14 against FF-OBJ-001 | Sponsor + BA (then PO) |

## 2. Layer 1 – Technical Health
| Signal | Threshold | Linked requirement | Action |
|---|---|---|---|
| Availability in operating hours (10:00–01:00) | Any outage > 1 min pages on-call; monthly ≥ 99.5 % | NFR-AVL-01 | Sev 1 (FF-SLA-001) |
| API error rate (5xx) | > 2 % over 5 min | NFR-OBS-01 | Sev 2 |
| Home screen real-user p90 | > 2.5 s for 1 h (A-08) | NFR-PERF-01, OI-02 | CTO prioritises fix |
| Rider offer delivery p95 | > 3 s over 15 min (A-05) | NFR-PERF-04 | Ops assigns manually |
| Database connections in use | > 80 % of pool for 5 min *(added after TKT-009)* | NFR-AVL-01 | Scale pool; Sev 2 |
| Backups | Hourly backup missing | NFR-REC-01 (RPO 1 h) | Sev 2 |
| Third-party spend | 50 % / 80 % of monthly budget | NFR-COST-01 | CTO + Finance review |

## 3. Layer 2 – Business Operation Alerts
A-01 to A-08 come from FF-TECH-001 §7; A-09 and A-10 were added in v1.1 from hypercare tickets.

| ID | Alert | Threshold (v1.1) | Who acts | First action |
|---|---|---|---|---|
| A-01 | Orders not accepted | ≥ 3 auto-cancels at one restaurant in 1 h, **excluding the last 15 min before closing** | Ops | Call restaurant; check tablet battery setting; pause store |
| A-02 | Payment failure rate | > 10 % of attempts in 15 min | CTO + Finance | Gateway status; COD-available message (PG-21) |
| A-03 | Webhook delay | Confirmation > 30 s for 5 orders in a row | CTO | Gateway; pending-order job (NFR-REL-04) |
| A-04 | No rider | ≥ 3 orders with no rider for 5 min | Ops | Call riders; manual assignment |
| A-05 | Offer delivery slow | p95 > 3 s over 15 min | CTO | Check push service; Ops assigns manually |
| A-06 | Stuck order | Any order in one state > 60 min | Ops | Investigate; complete or cancel with cause |
| A-07 | Refund failures | ≥ 3 refunds in the Finance queue in a day | Finance | Manual refund (BRU-47) |
| A-08 | Home load | Real-user p90 > 2.5 s for 1 h | CTO | Prioritise fix |
| **A-09** | Rider supply *(new)* | Online riders < 1 per 4 open orders between 18:30 and 21:30 | Ops | Message available riders; start manual dispatch early |
| **A-10** | OTP delay *(new)* | > 5 "OTP not received" resends in 15 min | CTO | Ask the SMS provider to switch route (IF-03) |

## 4. Layer 3 – Business Outcome Monitoring
Data source until the KPI dashboard (US-060) ships in R1.1: the daily order and event export, calculated in a standard spreadsheet by Ops. The BA built the first version during hypercare (FF-KPI-001 §3).

| KPI | Cadence | Reviewed in | Owner after closure | Escalate when |
|---|---|---|---|---|
| KPI-01, 03, 04, 05, 07, 08, 09, 12 | Daily | Ops stand-up 11:00 | Ops Head (Vikram) | Missed target 3 days in a row |
| KPI-02, 06, 10 | Weekly | Monday business review | Product Owner (Arjun) | Trend worsening 2 weeks in a row |
| KPI-11 | Monthly | Monthly business review | Product Owner | Below 20 % at day 30 |
| KPI-13 | Monthly | Monthly business review | Finance (Priya) | Negative two months running |
| KPI-14 | Per new zone | Zone launch review | CTO | Any code change needed to open a zone |

**Data quality checks (weekly, Ops):** every cancelled order has a cause; delivered + cancelled = placed; COD deposits match COD orders delivered; payouts match the payout files. An unreliable number does more harm than a missing one.

## 5. Decision Calendar (decisions that need monitoring data)
| When | Decision | Data needed | Owner |
|---|---|---|---|
| Week 4 (26-Mar) | **Recalibrate KPI targets** from 4 weeks of real data (FF-OBJ-001 §1 step 2) | KPI-01..12 | Sponsor + PO |
| Week 4 | **D-09** rider wait compensation | KPI-06 by restaurant, with its 75th percentile and food-wait guardrail (FF-OBJ-001 §7.2); A-04/A-09 counts; rider feedback | Sponsor |
| Week 4 | **D-16 review**: does FoodFlow keep paying for grace-period cancellations? | Grace cancellations count and cost (week 1: 7 orders, ₹2,130 [SIMULATED]) | Sponsor + Finance |
| Week 4 | **D-19** late-delivery compensation rule | Late orders > 50 min, complaints, goodwill given | Sponsor + Ops |
| Week 8 | Judge BO-04, BO-05, BO-06 against recalibrated targets | KPI-07, 08, 10, 11 | Sponsor |
| Month 6 | Judge BO-07a; decision on city 2 | KPI-13, pen test result (R-23) | Sponsor + Finance |

## 6. Stop-the-Line Criteria (pause the zone with `zone.indore.live` = false)
Agreed with the CTO and Ops before launch. Any **one** of these pauses ordering until the cause is fixed:
1. Money is wrong: double charge, wrong refund or wrong payout affecting more than 1 order, with the cause unknown.
2. Personal data is exposed to the wrong user.
3. Payments fail for more than 30 min with no COD fallback.
4. A rider safety incident linked to the app.

*Hypercare result [SIMULATED]: no stop-the-line criterion was met. TKT-005 (payment) was handled with the COD fallback and lasted 36 min in all, with payments recovering at 13:58.*

## 7. Ownership After Closure
| Until 05-Mar (hypercare) | From 08-Mar (BAU) |
|---|---|
| BA keeps this plan and the KPI sheet; daily 18:00 hypercare review | **Product Owner** owns this plan; Ops Head runs the daily KPI sheet; CTO owns alerts A-02, 03, 05, 08, 10 and Layer 1; Ops owns A-01, 04, 06, 09; Finance owns A-07 |
| Project team proposes threshold changes | Changes to thresholds go through the PO and are logged in this document's revision history |
