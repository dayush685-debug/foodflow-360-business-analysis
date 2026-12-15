# Design Feedback Register

| Document Control | |
|---|---|
| Document ID | FF-UX-007 |
| Version | 1.0 – Submitted for Gate 6 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | All Phase 6 reviewers (fictional) |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 6) |
| Status | **Approved – Gate 6 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

> **[SIMULATED]** The design review session and all comments below are **synthetic**. The BA wrote them to show the kinds of feedback a real Sponsor, Ops, Finance, CS, CTO, QA, a pilot restaurant and a rider would give. **No real users or stakeholders were consulted.** The dispositions and the resulting design changes are **[ACTUAL]**: the accepted items were applied to FF-UX-003 v1.0, FF-UX-005 and FF-BRC-001 v1.2.

**Session (simulated):** 20-Jan-2027, 2 hours, wireframes v0.9 projected screen by screen. The pilot restaurant owner and rider stand in for a real 30-minute walkthrough with two people from those groups. A real one is recommended before hi-fi (Action FB-A1).

**Dispositions:** Accepted = change made · Deferred = valid, later release · Rejected = not doing, with reason · Open = needs a decision.

| ID | Source (fictional) | Screen | Feedback | Category | Disposition | Rationale / action | Effect |
|---|---|---|---|---|---|---|---|
| FB-01 | Ops lead | RES-R02 | Show who accepted each order; at shift change nobody knows who handled what | Usability | **Accepted** | "Accepted by Ravi 7:50" on the card | FF-UX-003 |
| FB-02 | Pilot restaurant owner | RES-R03 | Large catering orders need up to 45–60 min; chips stop at 30 | Requirement gap | **Accepted** | "Other" accepts 5–60 min | FF-UX-003, FF-UX-005 §2.4 |
| FB-03 | Sponsor | CUS-S03 | Add an offers carousel at the top of Home | Scope | **Deferred** (Phase 2) | No promo engine in R1.0 (only one promo-code type, R1.1). A carousel without offers would be empty space; it reconsiders with the Phase 2 offers module | – |
| FB-04 | Finance lead | CUS-S15 | Show the full bill in order history, not only the total | Consistency | **Accepted** | Reuse the bill component (FF-UX-004 §4) | CUS-S15 spec |
| FB-05 | CTO | Admin menu | Confirm the role permission matrix against FR-ADM-01 before build | Clarification | **Accepted** (action) | Confirm in Sprint 1 refinement; FF-UX-002 §5 marked as proposal | Phase 7 |
| FB-06 | UX designer | CUS-S11 | Cancel button too prominent; risk of impulse cancels after the grace period | Usability | **Accepted** | Secondary style, consequence sheet (already in v1.0) | FF-UX-003 |
| FB-07 | CTO | CUS-S12, RID-D08 | Delivery OTP 4 digits but BRU-42 says 6 digits. Which one? | Rule conflict | **Accepted** | BRU-42 governs **login**. Delivery OTP is a separate 4-digit per-order code (easier to read aloud). BRU-19 updated | FF-BRC-001 v1.2 |
| FB-08 | Pilot rider | RID-D05 | A greyed "Picked up" button doesn't say why; riders will think the app is broken | Usability | **Accepted** | Disabled-state explanation text | FF-UX-003, FF-UX-005 §2.5 |
| FB-09 | Finance lead | ADM-A09 | Block a rider's payout until a COD shortfall is settled | Policy | **Open → D-14** | Withholding a gig worker's whole payout for a small variance raises fairness and possibly legal issues. BA recommendation: flag, deduct only the variance after rider acknowledgement, never block the full payout. Sponsor + Legal to decide by Sprint 2 | Decision log |
| FB-10 | CS lead | CUS-SX2 | No option for "order not received" | Requirement gap | **Accepted** | Added; skips item selection and creates a priority call-back (delivery was OTP-verified, so it needs investigation, not an automatic refund) | FF-UX-003 |
| FB-11 | QA lead | All timers | Countdowns must use server time or tests will be flaky and users will see wrong options | Technical | **Accepted** | IX-04 | FF-UX-005 §1 |
| FB-12 | Sponsor | CUS-S08 | Show "You save ₹X vs other apps" at checkout | Scope / legal | **Rejected** | Comparative price claims need verified, current competitor data for each order, which isn't possible. Misleading-advertisement risk. Transparency is shown through the itemised bill instead | – |
| FB-13 | Ops lead | ADM-A02 | Add a live map of all riders | Scope | **Deferred** (Phase 2) | Table + flags meets US-051; map adds maps cost and build effort | Phase 2 backlog |
| FB-14 | UX designer | All | Grey disabled buttons may fail contrast in hi-fi | Accessibility | **Accepted** (action) | Checked in hi-fi palette (D3 in FF-UX-006) | Hi-fi |
| FB-15 | Pilot restaurant owner | RES-R02 | Print a kitchen order ticket (KOT) on accept, as with other aggregators | Scope | **Deferred** → **CRC-03** | Printer integration not in scope. Workaround: tablet in kitchen view. Raised as a change-request candidate for R1.1 assessment | Tracker |

## Summary
| Disposition | Count | IDs |
|---|---|---|
| Accepted | 10 | FB-01, 02, 04, 05, 06, 07, 08, 10, 11, 14 |
| Deferred | 3 | FB-03, 13, 15 (CRC-03) |
| Rejected | 1 | FB-12 |
| Open | 1 | FB-09 → D-14 |
| **Total** | **15** | |

**Scope check:** the accepted items change no story's scope and add about 3 points (CTO simulated estimate), absorbed in the sprint buffer. FB-02 and FB-10 fill gaps in existing stories (US-030, US-020), so they are clarifications, not new scope.

**Follow-up action FB-A1:** run a real 30-minute walkthrough with one restaurant owner and one rider from the pilot city before hi-fi design. That will replace this simulation with real evidence.
