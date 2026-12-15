# UAT Test Plan – FoodFlow R1.0 Pilot

| Document Control | |
|---|---|
| Document ID | FF-UATP-001 |
| Version | 1.0 – Approved at Gate 10 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Vikram Singh (Ops), Rahul Verma (QA), Karan Malhotra (PM) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Written | 15-Dec-2026 (project calendar: issued 19-Feb-2027) |
| Status | **Approved – Gate 10** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Implements | FF-UATS-001 (UAT strategy) |

> This plan is **[ACTUAL]** BA work. The sessions it schedules are **[SIMULATED]**.

## 1. Objective and Deliverables
Obtain an informed business decision on R1.0 by **Wed 24-Feb 17:00**, so that deployment (Phase 11) can start on Thu 25-Feb.

| Deliverable | ID |
|---|---|
| UAT scenarios | FF-UATSC-001 |
| UAT test cases (+CSV) | FF-UATC-001 |
| Session record | FF-USR-001 |
| Feedback register (+CSV) | FF-UFR-001 |
| UAT defect log | FF-UDL-001 |
| Completion report | FF-UCR-001 |
| Sign-off document | FF-USO-001 |

## 2. Schedule
| When | Activity | Who | Output |
|---|---|---|---|
| Wed 17 – Thu 18 Feb | Write scenarios and cases from BRD §9; review with Ops, Finance and Support | BA | FF-UATSC-001, FF-UATC-001 draft |
| Fri 19-Feb | Case review sign-off by business owners (UE5); deploy RC2.1 to UAT env; load UD-1; smoke | BA, Ops, QA, CTO | Entry criteria checked |
| Fri 19-Feb 16:00 | Participant briefing by phone/WhatsApp: dates, what to bring, consent, dummy parcels | BA, Ops | Attendance confirmed |
| **Mon 22-Feb** | **Day 1 – live end-to-end session** with all three panels (detail §3) | All panels, Ops, Support | First-run results, feedback |
| Mon 22-Feb 18:30 | Daily triage (30 min): classify feedback; decide fixes under freeze | BA, QA, CTO, PO, Vikram | Decisions; build plan |
| Mon 22-Feb (parallel) | QA runs Gate 9 condition 4 cases on RC2.1; Finance + tax advisor decide DQ-20 | QA; Finance | Condition status |
| **Tue 23-Feb** | RC2.2 at 08:00 + smoke. **Day 2 – Ops, Support, riders' earnings, Finance preview**; retests of Day 1 failures | Ops, Support, Finance, D1, D3, D5, RA | Results, retests |
| Tue 23-Feb 18:30 | Daily triage | as Day 1 | Decisions |
| **Wed 24-Feb** | **Day 3 – Finance session** (statements, invoices, COD reconciliation), KPI check | Finance, Ops, BA | Results |
| Wed 24-Feb 13:00 | RC2.3 + smoke; retests of Day 2–3 failures | QA, users | Retest results |
| Wed 24-Feb 17:00 | **Sign-off meeting** (60 min): results, open decisions, recommendation | Sponsor, all leads, panel reps (RA, D1, C1) | FF-USO-001, Gate 10 request |

## 3. Day 1 Run Sheet (Mon 22-Feb)
| Time | Customers (FoodFlow office) | Restaurants (own premises) | Riders (zone) | Ops desk |
|---|---|---|---|---|
| 10:00–10:30 | Briefing: purpose, think-aloud, "we are testing the app, not you", consent | Ops visits RA; phone briefing RB, RC | Briefing at the rider hub | Board ready |
| 10:30–12:00 | Find, order, pay (UAT-01..03); access and zone (UAT-30, 31) | Receive, accept, queues (UAT-05..07); menu and store (UAT-32..34) | Online, offers, decline (UAT-08, 09, 11) | Watches dispatch timing (UAT-10) |
| 12:00–12:45 | Lunch break (restaurants' lunch rush: no UAT orders) | | | |
| 12:45–14:30 | Track, delay, deliver (UAT-04, 12, 18); COD (UAT-14, 15) | Prep extension, ready | Pickup, OTP, COD (UAT-12, 13, 15, 16) | OTP override, manual assign (UAT-13, 16) |
| 14:30–15:45 | Cancellations at every stage (UAT-19..24); payment failure (UAT-27) | Rejection, stop-preparing alert, auto-cancel (UAT-20, 22, 23) | – | Not-accepted alerts |
| 15:45–16:30 | Issues and refunds, ratings (UAT-25, 29); COD re-enable (UAT-17) | – | – | Support (Meera) |
| 16:30–17:00 | **Debrief with each group:** "What would stop you using this on a busy evening?" | Debrief by phone/visit | Debrief at hub | – |

Orders are spaced so that each restaurant has at most **2 orders in progress**; RA is visited in person because its setting (2 tablets, noisy counter) is the riskiest for alerts (discovery F-R5).

## 4. Daily Triage Rules (code freeze in force)
| Finding | Decision |
|---|---|
| Critical | Fix now; next build; retest by the user who found it |
| Major | Fix now if the CTO rates the change low risk; otherwise Sponsor decides: accept with a plan, or delay |
| Minor / Cosmetic | Hypercare or backlog; the participant is told |
| Requirement gap | Fix only if small and safe (display, text, configuration); update the baseline the same day |
| Change request | FF-CHG-001; not in R1.0 |
| Decision needed | Decision log; options to the Sponsor within 24 h |

## 5. Evidence and Recording
- For each case: result, build, participant, time, and observer notes (help given, hesitation, comments).
- Screenshots or screen recordings only with consent; no customer phone numbers or full addresses in evidence (BRU-40).
- Evidence references follow the pattern `EV-UAT-<day>-<case>`. **In this simulation no evidence files exist.**

## 6. Communication
| What | To | When |
|---|---|---|
| Daily UAT status (cases, defects, decisions needed) | Sponsor, PM, leads | 19:00 each day |
| Reply to every participant on their feedback | Participants | Within 2 days of sign-off |
| Decision papers (D-14, D-16) | Sponsor | 24-Feb, before the sign-off meeting |

## 7. Effort
| Role | Effort (h) |
|---|---|
| BA (facilitation, classification, reports) | 26 |
| QA (support, retests, smoke, Gate 9 conditions) | 20 |
| Developers (fixes) | 16 (budget for Critical/Major only) |
| Ops / Finance / Support leads | 6 / 6 / 3 |
| Panels | ≈ 5 h per person on Day 1; selected people on Days 2–3 |

## 8. Suspension and Resumption
UAT is **suspended** if a Critical defect stops a whole scenario group (for example, no orders reach restaurants) or if the UAT environment is unavailable for more than 1 hour. It **resumes** after the fix passes QA smoke. A suspension longer than half a day is escalated to the Sponsor, because it threatens the 26-Feb go-live.
