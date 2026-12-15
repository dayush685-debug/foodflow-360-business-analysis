# Interview Minutes – Delivery Partners (group session + timed pickups)

> ## ⚠ SIMULATED
> No riders were interviewed and no pickups were timed. Participants, quotes and timings are **synthetic**, created to show how qualitative and quantitative discovery is recorded. Treat all numbers as illustrative only.

| Document Control | |
|---|---|
| Document ID | FF-MOM-003 |
| Version | 1.0 |
| Facilitator / Minute-taker | Ayush Dubey (BA); Vikram Singh (Ops) attended (fictional) |
| Questionnaire | FF-IQ-001 §3 |
| Simulated date | 22-Dec-2026, 15:00–16:15, near a rider waiting point |
| Participants | 6 riders (D1–D6), all fictional; all work on 1–2 incumbent apps |

## 1. Timed Pickup Observation (synthetic data, n = 20 pickups at 4 restaurants)
| Measure | Value [SYNTHETIC] |
|---|---|
| Median wait at restaurant (arrival → pickup) | 11 min |
| 75th percentile wait | 17 min |
| Pickups where rider arrived before food was ready | 14 of 20 |
| Pickups where wait > 20 min | 3 of 20 |

**Use:** this would become the **proxy baseline for KPI-06** (target ≤ 8 min). Real data must replace it.

## 2. Key Findings

| # | Finding [SIMULATED] | Evidence | Count | Requirement implication |
|---|---|---|---|---|
| F-D1 | Unpaid waiting is the #1 frustration | D2: "I wait 15 minutes, then the order pays ₹30." | 6/6 | Prep-time-aware dispatch (BR-18); wait compensation (BR-29, D-09) |
| F-D2 | Riders decline orders when they can't see the drop distance or the earnings | D4: "If it's 7 km away for ₹35, I'm not going." | 5/6 | Show pickup distance, drop distance and earnings before accepting (BR-17) |
| F-D3 | Fear of penalties for declining | D1, D5 | 4/6 | No decline penalty in pilot (business rule BRU-11) |
| F-D4 | Want **daily** payouts; weekly is a reason not to join | D3: "I fill petrol every day. Weekly doesn't work for me." | 5/6 | **Conflicts with Finance preference (weekly)** → D-08 |
| F-D5 | COD cash is a burden and a safety risk | D6: "Carrying ₹4,000 at night is a problem." | 4/6 | Cash-in-hand limit (BR-22) |
| F-D6 | Prefer Hindi in the app | 4/6 | 4/6 | **Rider app Hindi support (BR-21) – new scope vs FF-SCOPE-001** |
| F-D7 | Accident and health insurance is a concern | D2, D3 | 3/6 | **New stakeholder:** insurance partner (STK-21) – business arrangement, not software. SOS / emergency contact button (FR-RID-12) |
| F-D8 | Low-end Android phones (2–3 GB RAM), battery anxiety | 6/6 | 6/6 | NFR: low battery and data use; works on Android 9+ with 2 GB RAM |
| F-D9 | Need to call the customer when the address is unclear | 6/6 | 6/6 | Contact during active order (BR-15, D-10) |

## 3. Insight for the Sponsor
Riders work for **whoever gives them steady orders and fair pay today.** FoodFlow can't out-volume incumbents in the pilot, so it has to compete on **less waiting, visible earnings and faster payouts**. These are cheap to deliver compared with incentive spending.

## 4. Action Items
| # | Action | Owner | Due |
|---|---|---|---|
| AI-12 | Cost options for daily vs twice-weekly vs weekly rider payouts | Finance | 28-Dec-2026 |
| AI-13 | Get quotes for group accident insurance for gig riders | Ops | 08-Jan-2027 |
| AI-14 | Add STK-21 (Insurance partner) to stakeholder register at next revision | BA | Phase 3 |
