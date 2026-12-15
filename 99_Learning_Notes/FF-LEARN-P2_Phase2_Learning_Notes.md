# Phase 2 Learning Notes – Requirement Gathering & Competitor Analysis

| Document ID | FF-LEARN-P2 | Version | 1.0 | Created | 15-Dec-2026 |
|---|---|---|---|---|---|

## 1. Concepts in plain language

| Concept | Simple meaning | FoodFlow example |
|---|---|---|
| **Elicitation** | Drawing requirements out of people; they rarely hand them over ready-made | Asking "tell me about your last delivery order" instead of "what features do you want?" |
| **Business vs functional vs non-functional requirement** | BR = what the business needs; FR = what the system does; NFR = how well it does it | BR-12 unmissable alerts → FR-RES-06 repeating alert → NFR-PERF-03 alert within 5 s |
| **Business rule** | A policy the business decides, which the system enforces | BRU-04: no refund after the 60-second grace period, unless CS overrides |
| **MoSCoW** | Must / Should / Could / Won't (this time) | BR-28 multi-brand login is Won't, with a workaround |
| **Gap analysis** | Current state vs desired state; the difference is what to change | Rider wait 11 → 8 min |
| **Triangulation** | Checking a finding from more than one source | Rider wait seen in rider interviews **and** timed pickups **and** restaurant observation |
| **Confirmation bias** | Hearing only what supports your idea | We found evidence *against* DH-01 (lower commission) and recorded it |

## 2. Turning vague statements into requirements: a 5-step method
1. **Capture verbatim:** "I want to call the customer."
2. **Ask why, up to 5 times:** for address issues and substitutions.
3. **Separate need from solution:** the need is *contact*; the solution (seeing their phone number) breaks privacy.
4. **Make it measurable / testable:** "without revealing phone numbers" (NFR-PRIV-02).
5. **Trace it:** source (MoM-002 F-R8) → BR-15 → FR-RES-15 / FR-INT-05 → decision D-10.

Every requirement should answer: **Who needs it? Why? How will we know it's done? Where did it come from?**

## 3. What a real BA does in this phase (that juniors skip)
- **Interviews about past behaviour**, not wish lists.
- **Observes the real environment** (a noisy kitchen at 9 pm), because people don't report what they've stopped noticing.
- **Records evidence that hurts the plan.** Here: competitors' zero-commission moves and "volume matters more than commission".
- **Escalates policy decisions** (payout frequency, who pays for cancellations) instead of quietly choosing.
- **Shows the scope delta** at the gate, so scope growth is approved explicitly.
- **Pre-agrees a cut list** while everyone is calm.

## 4. Common junior-BA mistakes in this phase
1. Asking "What features do you want?", which produces a competitor's feature list.
2. Writing solutions as requirements ("Add a call button").
3. Marking everything as Must (our first pass was 85%).
4. Treating a survey of 60 people as the truth about a market.
5. Copying competitor features without asking "which of *our* problems does this solve?"
6. Forgetting NFRs until testing, then discovering riders' phones can't run the app.
7. Losing the source of a requirement, so nobody can later say why it exists.

## 5. Interview Questions & Model Answers

**Q1. How do you gather requirements from stakeholders who don't know what they want?**
Ask about past behaviour and pain ("tell me about the last time an order went wrong"), observe their work, and show simple prototypes later. On FoodFlow, observing a kitchen at peak revealed missed alerts that no one mentioned in interviews.

**Q2. What's the difference between a business requirement, a functional requirement and a business rule?**
A BR states the business need ("restaurants must not miss orders"). An FR states the system behaviour ("repeat the alert until acknowledged"). A business rule is a policy the system enforces ("auto-cancel if not accepted in 3 minutes, full refund"). Rules often change without the FR changing, so keep them separate.

**Q3. Explain MoSCoW. How do you stop everything becoming a Must?**
Must means "we delay launch without it". I test each Must by asking for a workaround: if one exists, it's a Should. I also check effort share. DSDM suggests Musts ≤ ~60%. On FoodFlow the first pass was 85%; after challenging it we reached 74% and pre-agreed a cut list.

**Q4. A stakeholder asks for a feature because a competitor has it. What do you do?**
Ask which business problem it solves and which KPI it moves. If the answer is weak, record it as Won't or Phase 2. The Sponsor asked for coupons "like Swiggy". We kept one simple promo code (an acquisition lever) and deferred the full engine.

**Q5. Two stakeholders disagree (riders want daily pay, Finance wants weekly). How do you handle it?**
Make both positions and their costs visible, find options (daily, twice-weekly, weekly), recommend one with reasoning, and escalate the decision to the accountable person (the Sponsor). The BA facilitates; they don't decide policy.

**Q6. How do you do competitor analysis without just copying?**
Compare on dimensions that matter to *your* problem (pricing, reliability, transparency, tools), separate sourced facts from assumptions, decide what to copy (table stakes) vs avoid, and derive positioning. Our research found a zero-commission entrant, so we moved positioning from "cheapest" to "most reliable and transparent".

**Q7. What is gap analysis and is every gap solved with software?**
It compares current and desired state. No: on FoodFlow, 4 of 12 experience gaps were policy or operations (payout frequency, insurance, onboarding team, cancellation policy).

**Q8. How do you write a good NFR?**
Make it measurable, testable, and linked to a business reason. "Fast" is not an NFR; "new-order alert reaches the restaurant within 5 s at p95" is, because late alerts cause missed orders and cancellations.

**Q9. What's an assumption log and why keep it alive?**
It records what we believe but haven't proven, with status and evidence. Our "lower commission attracts restaurants" assumption was provisionally invalidated in Phase 2. Without the log, the BRD would have been built on it.

**Q10. What does a requirement sign-off mean in Agile?**
It's agreement that requirements are good enough for the next step, not a permanent freeze. After sign-off, changes go through change control so their impact on time, cost and KPIs is visible.

## 6. Practice Exercises
1. **Vague → specific:** convert "the restaurant dashboard should be easy to use during rush hours" into one BR, two FRs and one NFR, with traceability.
2. **Challenge a MoSCoW call:** pick one Must in FF-BRR-001 that you think could be a Should. Write the workaround.
3. **Decide D-08 yourself:** daily vs twice-weekly vs weekly rider payouts. Consider rider adoption, Finance effort and bank charges.
4. **Interview practice:** write 3 follow-up probes for the answer "Riders always come too early."
5. **Phase 1 exercise answer (stakeholders):** the missing stakeholder was the **insurance partner** for riders (STK-21), found through rider interviews. Did you find others? (Possible: menu photographer/content team; customer-support vendor; bank for payouts.)
