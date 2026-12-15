# Change Request Register

| Document Control | |
|---|---|
| Document ID | FF-CHG-001 |
| Version | 1.3 – Approved at Gate 7; CHG-09 added in Phase 9; CHG-10..12 from UAT (Phase 10); CHG-13 from hypercare (Phase 12) (living register) |
| Owner | Ayush Dubey, Business Analyst (CCB secretary) |
| Reviewers | Neha Kapoor (CTO), Priya Nair (Finance), Vikram Singh (Ops) – fictional |
| Approver | Arjun Rao, Sponsor (CCB chair, fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: as at 05-Feb-2027) |
| Status | **Approved – Gate 7 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

> **[SIMULATED]** The CCB meetings and requesters are fictional. The impact analyses and recommendations are the BA's own work.

**ID note:** BRD IDs CR-01 to CR-10 are **compliance requirements** (e.g. CR-01 DPDP, CR-02 tax advisor). To avoid confusion, change requests use **CHG-**. The earlier change-request candidates CRC-01, CRC-02 and CRC-03 are renumbered CHG-01, CHG-02 and CHG-03.

## 1. How Change Requests Are Evaluated
**Change control board (CCB):** Sponsor (decides), CTO (effort and feasibility), BA (impact analysis, record), Ops/Finance/Legal when affected. Meets Fridays for 30 min; urgent items by email within 24 h.

| Criterion | Question | Scale |
|---|---|---|
| Value | Which objective (BO-xx) does it move, and by how much? | 1–5 |
| Urgency | Does the pilot need it to run or to learn? | Launch-blocking / pilot learning / later |
| Effort | Story points (CTO) + other teams' effort | pts |
| Risk | Legal, safety, money, data, regression | L / M / H |
| Capacity | What gets moved out if this comes in? | Swap named |

**Decision rule for R1.0 (capacity has no slack, R-20):** a change enters R1.0 only if it is launch-blocking (legal, safety, money accuracy) **and** a same-size item is swapped out, **or** it is configuration-only. Everything else goes to R1.1 or Phase 2 with a reason.

## 2. Register
| ID | Request | Raised by / date | Value | Effort | Risk | Impact analysis | Decision | Status |
|---|---|---|---|---|---|---|---|---|
| CHG-01 | Referral programme (ex-CRC-01) | Sponsor, BRD review RC-06 | 2 – no pilot objective covers acquisition (BO-01..07 are about conversion, operations and economics) | 8 pts + fraud rules + credit ledger | M (abuse) | Needs a wallet or credit system, which is out of scope (BRD §5.2) | **Deferred – Phase 2** | Closed |
| CHG-02 | Ops edits delivery address before pickup (ex-CRC-02) | Phase 5 gap G-PM-01 | 3 (BO-04 completion, BO-05 cancellations) | 3 pts | M (rider rerouting) | Within zone, ≤ 1 km from the original; ETA and fee recalculated; customer notified | **Approved – R1.1** | Backlog |
| CHG-03 | Kitchen order ticket printing (ex-CRC-03) | Pilot restaurant, design review FB-15 | 3 (restaurant adoption) | 5 pts + printer variety | M (device support) | Workaround: a tablet in the kitchen. Ops is surveying printer models at 15 pilot restaurants by 12-Feb | **Under assessment – R1.1 candidate** | Open |
| CHG-04 | Scheduled orders ("order for later") | Sponsor, Sprint 1 review, 29-Jan | 3 | ≈ 13 pts: dispatch, acceptance windows, ETA, cancellation rules | H (touches the core state machine weeks before launch) | Would need the dispatch logic, still being built in S2, to change. No pilot data shows demand | **Rejected for R1.0/R1.1 → Phase 2 backlog** with a trigger: ≥ 5 % of support contacts ask for it | Closed |
| CHG-05 | Restaurant payouts twice weekly instead of weekly | Pilot restaurants via Finance, 27-Jan | 4 (restaurant cash flow → supply retention, supports BO-04) | 0 dev pts (`payout.restaurant_schedule` config) + Finance effort + bank charges | L | Configuration only (BRU-39 cycle). Finance to confirm bank charges and reconciliation effort | **Approved in principle** – switch after 2 stable pilot weeks; BRU-39 text updated then | Approved (config) |
| CHG-06 | Delivery instructions field for riders | CS lead, 26-Jan | 2 | 1 pt | L | Workaround: the address "landmark" field | **Approved – R1.1** | Backlog |
| CHG-07 | **D-15 simplification set** (10 stories, −16 pts) | BA + CTO, S1 forecast, 01-Feb | Protects the launch date | Saves 16 pts | M (more manual work for Ops/Finance) | See FF-SRN-001 §3. AC impact: AC-016-01 (15 s → 30 s), US-025 checklist. No BR loses coverage | **Approved at Gate 7 (D-15)** | Approved – applied to AC v1.3 |
| CHG-08 | GST summary report export | Finance, 25-Jan (scope creep SC-04) | 2 | 2 pts | L | Finance can build it from the invoice CSV for the pilot | **Approved – R1.1** | Backlog |
| CHG-09 | Per-order GST breakdown column on the restaurant statement (from DEF-013, system test) | Finance (Priya), 18-Feb | 2 | ≈ 1 pt | L | Current statement meets AC-057-01; overlaps CHG-08 (GST report) – assess together | **Under assessment – R1.1** | Raised in Phase 9 [SIMULATED] |
| CHG-10 | Countdown "Free cancellation for 0:45" on the order screen (UFB-03) | Customer C1, UAT, 22-Feb | 3 (fewer late-cancel complaints, BO-05) | ≈ 1 pt | L | Current behaviour meets AC-019-03 (₹0 shown before confirming). Would also reduce Support calls | **Logged – R1.1 assessment**; not R1.0 (code freeze) | Raised in Phase 10 [SIMULATED] |
| CHG-11 | Stock quantity per item ("only 5 left") (UFB-15) | Restaurant RC, UAT, 22-Feb | 2 | ≈ 5 pts (stock decrement, concurrency) | M | One-tap out-of-stock (US-026) meets the BR-11 need for the pilot | **Logged – R1.1 assessment** | Raised in Phase 10 [SIMULATED] |
| CHG-12 | Standard reason pick-list for Support refunds (UFB-25) | Support (Meera), UAT, 23-Feb | 2 (consistent refund data for KPI analysis) | ≈ 1 pt | L | Free-text reason meets US-054 | **Logged – R1.1 assessment** | Raised in Phase 10 [SIMULATED] |
| CHG-13 | Validate IFSC format when Ops enters rider and restaurant bank details (TKT-011) | Finance (Priya), hypercare, 01-Mar | 3 (payout accuracy, rider trust) | ≈ 1 pt | L | One payout line rejected in the first run; corrected manually next day. Format check (11 characters, bank code + 0 + branch) at entry; no external lookup | **Logged – R1.1 assessment** *[SIMULATED request]* | Maintenance backlog MB-05 |

## 3. Summary
| Decision | Count | IDs |
|---|---|---|
| Approved – R1.1 | 3 | CHG-02, 06, 08 |
| Approved – configuration (no build) | 1 | CHG-05 |
| Deferred / rejected → Phase 2 | 2 | CHG-01, 04 |
| Approved – baseline simplification | 1 | CHG-07 (D-15) |
| Open – under assessment | 6 | CHG-03, CHG-09 (Phase 9), CHG-10, 11, 12 (UAT), CHG-13 (hypercare) – handed to the R1.1 backlog owner (FF-MNT-001 §4) |
| UAT requests already decided | – | Scheduled orders (UFB-04) counted as demand evidence for CHG-04's trigger; KOT (UFB-12) → CHG-03; instructions (UFB-19) → CHG-06 |
| **Points added to R1.0** | **0** | Capacity protected; R1.1 gains 6 pts |
