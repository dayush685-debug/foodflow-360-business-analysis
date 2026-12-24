# Developer Requirement Clarification Log

| Document Control | |
|---|---|
| Document ID | FF-DCL-001 |
| Version | 1.4 – deep-audit corrections, 24-Dec-2026: summary count (QI-38). Before that: v1.3 – Approved at Gate 7; DQ-22/23 added in Phase 8; DQ-24/25 added and DQ-22/23 answered in Phase 9; DQ-20 answered in Phase 10; DQ-21 decided in Phase 11 (living log) |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: 18-Jan – 05-Feb-2027) |
| Status | **Approved – Gate 7 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

> **[SIMULATED]** The developers and the timing of their questions are fictional. The questions are realistic ones, and the **answers are real BA decisions**. Where an answer changed a baseline document, that change was made and is listed in the "Baseline impact" column.

**How the log works:** anyone can raise a question in stand-up, in refinement or on the team channel. The BA logs it the same day, answers it or finds the decision-maker, and records the answer here. **A question answered only in chat doesn't exist for QA or the next developer.** Target answer time: 1 working day, or 4 hours if the question blocks work.

| ID | Raised (date, by) | Story | Question | Answer | Decided by | Answered | Baseline impact |
|---|---|---|---|---|---|---|---|
| DQ-01 | 19-Jan, Karan | US-010 | Rounding: half-up or banker's rounding? ₹386.50 → ₹386 or ₹387? | Half-up to the nearest rupee, applied only to the final line, with the rounding line shown. ₹386.50 → ₹387 | BA (SRS §5.1) + Finance | 19-Jan | None – worked example added to RCD-02 |
| DQ-02 | 19-Jan, Karan | US-013 | Is the ₹800 COD cap on the item total or the amount payable? | **Amount payable**, after discount, taxes and rounding | Finance (Priya) | 23-Jan (4 days – Finance unavailable) | BRU-30 v1.3 text. **Blocked US-013 → carried to S2** |
| DQ-03 | 20-Jan, Divya | US-030 | Does the 180 s acceptance timer start at PLACED or when the dashboard shows the order? | At PLACED, in server time. If no acknowledgement by 120 s, Ops is alerted (they may phone the restaurant) | Ops (Vikram) | 20-Jan | BRU-08 v1.3 text |
| DQ-04 | 20-Jan, Sameer | US-029 | A restaurant has two tablets. Does acknowledging on one stop the alert on both? | Yes – acknowledgement is per order, not per device. Both show who acknowledged (FB-01) | BA | 20-Jan | None |
| DQ-05 | 21-Jan, Sameer | US-028 | Does pausing the store affect orders being prepared? | No. Covered by AC-028-03 (from Phase 5 gap G-PM-02) | BA | 21-Jan | None (already specified) |
| DQ-06 | 21-Jan, Aditi | US-006 | Should search show out-of-stock dishes? | Yes, marked "Out of stock" and sorted after available items, consistent with the menu (US-026) | BA + UX | 21-Jan | None |
| DQ-07 | 21-Jan, Aditi | US-005 | A restaurant closes at 23:00 and it is 22:50. Can a customer still order? | **No rule existed.** Agreed: "Closes soon" label, and checkout blocked if closing within 20 min (configurable) | Ops (Vikram), confirmed by PO | 22-Jan | **New rule BRU-48**; AC-005-04 |
| DQ-08 | 22-Jan, Divya | US-025 | How many category levels: categories inside categories? | **One level.** The AC says "categories" and the wireframe shows one level. Sub-categories were being built – see scope creep SC-05 | BA | 22-Jan | None – work trimmed |
| DQ-09 | 18-Jan, Sameer | US-025 | Photo size and format? | JPG/PNG ≤ 2 MB, compressed by the server; photo optional | BA (AC checklist) + CTO | 19-Jan | None |
| DQ-10 | 22-Jan, Aditi | US-001 | Android SMS auto-read needs an app hash in the SMS text. Is the DLT template approved with it? | No – the template was submitted without the hash. Ops resubmitted it on 22-Jan; approved 28-Jan. Until then, manual OTP entry in test | CTO + Ops | 22-Jan | Dependency log (DEP) – lead time noted |
| DQ-11 | 27-Jan, Karan | US-012 | Should payments be authorised now and captured later, or auto-captured? | Auto-capture. Restaurant rejection is handled by refund (BRU-21/24), which is simpler and matches the gateway default | CTO + Finance | 27-Jan | None |
| DQ-12 | 28-Jan, Farhan | US-045 | What if the restaurant marks food ready before dispatch_at? Or extends prep after a rider is assigned? | Ready early → search starts immediately. Extension after assignment → the rider is told the new ready time, with no reassignment. Full cases in RCD-01 | BA + Ops | 29-Jan | RCD-01 issued |
| DQ-13 | 28-Jan, Divya | US-019 / US-030 | The customer cancels in the same second the restaurant accepts. Which wins? | Whichever the server saves first (order version check). The loser gets "Order status changed" and a fresh refund quote. See RCD-03 | CTO + BA | 29-Jan | RCD-03 issued |
| DQ-14 | 25-Jan, Aditi | US-008 | Where does the FSSAI number come from, and what if it's missing? | From the onboarding record (US-049). A restaurant can't go live without it (BRU-33), so it is never missing | BA | 25-Jan | None |
| DQ-15 | 26-Jan, Sameer | US-024 | Can staff see the customer's name on the order? | First name only (BRU-40). No phone number or full address until a rider is assigned – and the restaurant never sees the address | BA | 27-Jan | None |
| DQ-16 | 27-Jan, Aditi | US-009 | Does the cart survive an app restart? | Yes, for 24 h. Prices and stock are revalidated at checkout (AC-010-04) | BA | 27-Jan | None |
| DQ-17 | 29-Jan, Rohit | US-039 | AC-039-02 says "You're not at the restaurant", but the interaction spec says "Move closer to the restaurant to confirm pickup". Which one? | The interaction spec wins: it came later and was approved at Gate 6 (FB-08). AC updated | BA | 29-Jan | AC-039-02 v1.3 wording |
| DQ-18 | 02-Feb, Karan | US-054 | Does an item-level refund include part of the delivery fee? | No, unless the whole order is affected. Item price + proportionate packaging + tax on those lines (SRS §5.4). Examples in RCD-02 | BA + Finance | 02-Feb | RCD-02 issued |
| DQ-19 | 03-Feb, Nisha | US-041 | If D-15 is approved, does the rider app need any deposit screen at all? | D-15 approved: the rider app shows cash-in-hand and the limit only; Finance records deposits in admin (ADM-A09) | PO | 05-Feb | US-041 simplified (D-15) |
| DQ-20 | 02-Feb, Divya | US-057 | When a restaurant-fault item refund includes GST (e.g. ₹2.25), is the GST recovered from the restaurant's payout or absorbed by FoodFlow? | The restaurant bears the refunded item value **without** GST (₹45.00 in Example E); FoodFlow reverses the GST, because it pays GST on restaurant services as the e-commerce operator **[SIMULATED decision, 22-Feb; ASSUMPTION – tax treatment to be confirmed by a real tax advisor]** | Finance + tax advisor (escalated by Sponsor at Gate 9) | 22-Feb (open 20 days) | DEF-012 fixed in RC2.2; AC-057-01 unchanged (the statement formula already deducts "attributable refunds") |
| DQ-21 | 02-Feb, BA (from RCD-03) | US-019 / US-053 | When a customer cancels within the grace period after the restaurant started cooking, who bears the food cost: the restaurant or FoodFlow? BRU-22 sets the refund but not the cost bearer, yet every cancellation must log one (AC-019-05) | **Decided (D-16, option A):** FoodFlow bears it during the pilot; the restaurant is paid for food prepared after acceptance; cost tracked and reviewed after 4 pilot weeks. Decided by the learner on the Sponsor's behalf **[SIMULATED calendar: 25-Feb]** | Sponsor + Finance | 25-Feb (open 23 days) | BRU-22 v1.5 (pending Gate 11); config `cancel.grace_cost_bearer`; UAT-43 re-run 25-Feb |
| DQ-22 | 09-Feb, Rahul (QA, from FF-TST-001 §7) | All timer rules | Can QA control server time on the QA environment (test clock) to test 24 h, 48 h and 90-day rules, or must timestamps be back-dated in the database? | QA env has a test-clock hook for scheduler jobs; for 24 h / 48 h / 90-day windows QA back-dates timestamps with a CTO-approved script **[SIMULATED]** | CTO | 12-Feb | None (test approach only) |
| DQ-23 | 09-Feb, Rahul (QA, from TC-DSP-015) | US-046 | After how long without a heartbeat is an assigned rider treated as offline, so the order returns to search (RCD-01 case 9)? | Offline after **45 s** without a heartbeat; config `rider.offline_after_sec` (45). TC-DSP-015 re-run 18-Feb **[SIMULATED]** | CTO | 17-Feb | New config key (BRC §2 parameter list at next revision) |
| DQ-24 | 16-Feb, BA (from DEF-011, exploratory EXP-RID-1) | US-039 | Indoors, GPS can be 80–120 m off. Should the 200 m pickup check allow for the reported accuracy? | Accept when distance − reported accuracy (counted up to 100 m) ≤ 200 m **[SIMULATED]** | PO + Ops | 16-Feb | AC-039-02 v1.4 (pending Gate 9) |
| DQ-25 | 16-Feb, BA (from DEF-023, system test) | US-054 | Is the '3 failures in 24 h' refund limit counted per refund or per customer? | Per refund transaction **[SIMULATED]** | PO | 16-Feb | BRU-47 v1.4 (pending Gate 9) |

## Summary
| Measure | Value |
|---|---|
| Questions logged | 25 |
| Answered | 25 (19 within 1 working day) – *count corrected in v1.2* |
| Open | 0 |
| Led to a baseline change | 7: BRU-08, BRU-30, BRU-48 (new), AC-005-04, AC-039-02, BRU-47, BRU-22 |
| Led to a clarification document | 3: RCD-01, RCD-02, RCD-03 |
| Revealed scope creep | 1 (DQ-08 → SC-05) |
| Blocked a story | 1 (DQ-02 → US-013 carried over) |

**Pattern the BA should act on:** 4 of 25 questions came from rules being missing or ambiguous at the boundaries (DQ-02, DQ-07, DQ-12, DQ-21). The Phase 8 test design should probe the remaining rule boundaries **before** the build, not after.
