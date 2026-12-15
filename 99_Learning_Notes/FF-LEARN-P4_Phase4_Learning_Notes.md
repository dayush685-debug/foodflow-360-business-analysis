# Phase 4 Learning Notes – Requirement Analysis & SRS

| Document ID | FF-LEARN-P4 | Version | 1.1 (final audit: points total corrected) | Created | 15-Dec-2026 |
|---|---|---|---|---|---|

## 1. Concepts in plain language

| Concept | Simple meaning | FoodFlow example |
|---|---|---|
| **SRS** | The precise "what the system does and how well" document, written for developers and testers | FF-SRS-001 + its document set |
| **User story** | A small slice of value from a user's view: As a… I want… so that… | US-030 accept with prep time |
| **Acceptance criteria** | Conditions that must be true for a story to be "done"; testable | AC-030-03 auto-cancel at 180 s |
| **Given-When-Then** | Context → action → expected outcome | Given accepted 61 s ago, When customer cancels, Then refund ₹0 |
| **Use case** | Full end-to-end interaction, including alternate and failure paths | UC-03 place and pay (5 exception flows) |
| **RTM** | A table proving every requirement is built and tested, and nothing is built without a reason | FF-RTM-001, 105 rows |
| **INVEST** | Independent, Negotiable, Valuable, Estimable, Small, Testable | No story larger than 8 points |
| **Story points** | Relative size, not hours; teams calibrate to their own velocity | 243 points in the backlog (FF-US-001) |
| **Definition of Done** | Quality bar for *every* story (tests, review, no Critical bugs) | FF-AC-001 header |
| **State machine** | Allowed states and transitions; anything else is rejected | SRS §6: 10 transitions |

## 2. Stories vs Use Cases vs FRs: why have all three?
- **FRs** ("The system shall…") are precise and good for contracts and testing, but hard to prioritise as units of value.
- **User stories** are what the team plans and builds in sprints, and keep the *who* and *why* visible.
- **Use cases** keep the *whole journey* coherent and force you to write the failure paths ("payment debited but no webhook") that stories often miss.

In interviews, say: "We used stories for delivery, use cases for end-to-end behaviour and exceptions, and an RTM to link both back to business requirements."

## 3. What a senior BA does in this phase that juniors skip
1. **Specifies cross-cutting behaviour once** (bill calculation, dispatch, ETA, refunds, state machine), so four teams don't build four slightly different versions.
2. **Adds boundary values** to criteria (₹800 vs ₹801 for COD; 60 vs 61 s grace). This is where real defects hide.
3. **Separates rules from features** and makes rule values configurable (BRU catalogue with parameters).
4. **Checks the requirements against capacity.** The most valuable finding of Phase 4 wasn't a requirement. It was that **the Must scope is ~142% of estimated capacity.**
5. **Corrects earlier mistakes openly.** The Phase 2 cut list proposed "manual credit" for promos, which would need a wallet, and we'd ruled wallets out (C-06). It's corrected and logged as v1.1, not quietly changed.
6. **Writes NFR verification methods.** If nobody can verify an NFR, it's only a wish.

## 4. Common junior-BA mistakes in this phase
1. Stories that are really tasks ("Create database table for orders").
2. Acceptance criteria that repeat the story ("User can log in successfully").
3. No negative or boundary cases.
4. Writing UI design into requirements ("blue button at the top right").
5. An RTM built once and never updated. It's a living document through UAT.
6. Treating story points as hours, or as a promise.
7. Signing off an SRS without the CTO confirming feasibility and the QA lead confirming testability.

## 5. Interview Questions & Model Answers

**Q1. How do you write a good user story? Give an example.**
"As a restaurant staff member, I want to accept an order with a prep time or reject it with a reason, so that the customer and rider get accurate timings." Good stories follow INVEST: valuable to a user, small enough for a sprint, and testable through acceptance criteria.

**Q2. Write acceptance criteria for a cancellation feature.**
Given the order was accepted 45 seconds ago, When the customer cancels, Then a 100% refund is shown and issued. Given it was accepted 61 seconds ago, Then the refund shown is ₹0 with a "Contact support" option. Given it is picked up, Then no cancel option is shown. I include boundaries (60/61 s) because that's where defects hide.

**Q3. What's the difference between a use case and a user story?**
A story is a small slice of value for planning. A use case describes the full interaction, including alternate and exception flows. On FoodFlow, UC-03 captured "payment debited but webhook missing", which became its own story (US-014) and NFR (REL-04).

**Q4. What is an RTM and how do you use it?**
It links each business requirement to functional requirements, stories, design, test cases and UAT. I use it to prove coverage (every Must BR has stories and tests), to run impact analysis on change requests, and to stop gold-plating (anything built must trace back to a BR).

**Q5. How do you write non-functional requirements?**
Measurable, linked to a business reason, with a verification method. "New-order alert reaches the restaurant within 5 s at p95, verified by end-to-end timing from payment webhook to dashboard", because a late alert becomes a missed order.

**Q6. What do you do when the requirements don't fit the timeline?**
Quantify it (Must 204 points vs about 144 capacity), and give options with costs: add people, simplify stories while keeping the business outcome, slip the date, or cut scope. Recommend one, and set a measurable trigger for revisiting it (Sprint 1 velocity). Never silently squeeze the team or cut quality.

**Q7. What's a business rule versus a functional requirement?**
A rule is business policy ("COD only up to ₹800"); the FR is system behaviour that enforces it ("offer COD only when eligible"). Keeping rules separate and configurable lets Finance change ₹800 to ₹1,000 without a release.

**Q8. How do you make sure the SRS is technically feasible and testable?**
Review with the CTO for feasibility and estimates, and with the QA lead for testability. QA's earlier comments (e.g., on BR-02) changed criteria into measurable ones. Sign-off includes both.

**Q9. What is a Definition of Done versus acceptance criteria?**
Acceptance criteria are specific to one story. The Definition of Done is the quality bar for every story: tests, code review, no Critical defects, events logged, works on reference devices.

**Q10. Why specify an order state machine in an SRS?**
Because order status drives refunds, notifications, dispatch and KPIs across four apps. A table of allowed transitions, with guards and side effects, prevents impossible states such as "delivered" before "picked up".

## 6. Practice Exercises
1. **Write GWT** for US-023 (reorder) including one negative and one boundary case.
2. **Trace a change:** the Sponsor wants COD up to ₹1,000. Using the RTM and BRC, list every artefact affected. (Hint: it's a configuration change. Which tests still need re-running?)
3. **Decide D-13:** do you accept Options A + B, or would you argue for a 1-week slip? Write a 5-line recommendation.
4. **Split a story:** US-051 (live order board, 8 points) is the largest admin story. Split it into two INVEST-compliant stories.
