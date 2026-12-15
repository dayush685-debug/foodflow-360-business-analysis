# Phase 1 Learning Notes – Project Initiation & Scope

| Document ID | FF-LEARN-P1 | Version | 1.0 | Created | 15-Dec-2026 |
|---|---|---|---|---|---|

## 1. Concepts in plain language

| Concept | Simple meaning | FoodFlow example |
|---|---|---|
| **Project Charter** | The "permission slip" for the project: why it exists, who's in charge, what it costs, when it ends | FF-CHARTER-001 – Sponsor authorises ₹36 L, 12 weeks, MVP scope |
| **Problem statement** | The pain, who feels it, the cost of it – **without** describing the solution | "Restaurants lose margin, riders wait unpaid, customers face cancellations" – not "build an app" |
| **SMART objective** | Specific, Measurable, Achievable, Relevant, Time-bound | "Simplify ordering" → "≥ 60% checkout conversion within 4 weeks of launch" |
| **Baseline** | The "before" number you compare against | FoodFlow has none – so targets are hypotheses until pilot data arrives |
| **Scope / in-out matrix** | A list of what we will and will *not* build, with reasons | Wallet is OUT because it needs an RBI licence |
| **Stakeholder** | Anyone who affects or is affected by the project | Riders have low individual power but huge collective power |
| **Power/Interest grid** | Decides how much attention each stakeholder gets | Investors: keep satisfied; Ops Head: manage closely |
| **RACI** | Who does it (R), who owns it (A – only one!), who gives input (C), who is told (I) | Ops Head is A for UAT; BA is R for coordinating it |
| **Risk vs. Issue** | Risk = might happen; Issue = has happened | Gateway delay is a risk today; an issue if Week 6 passes without activation |
| **Assumption vs. Constraint** | Assumption = believed true, unproven; Constraint = a fixed limit | "25 restaurants by launch" vs. "12-week deadline" |
| **ROM estimate** | Early rough estimate, −25% to +75% accuracy | ₹36 L could really be ₹27–63 L; refined after SRS |
| **Iron triangle** | Scope, time, cost – fix two, the third must flex | Date and budget fixed → scope must flex |

## 2. Why each deliverable exists (and how companies actually use it)
- **Charter** – Without it, nobody can say "no". In companies it's the document you point to when someone asks for something outside the mandate.
- **Scope matrix** – The #1 defence against scope creep. Out-of-scope items with reasons stop the same debate happening every week.
- **Stakeholder register** – Prevents the classic failure of discovering a key approver (e.g., Finance for refunds) during UAT.
- **RACI** – Removes "I thought you were doing that". Used heavily in sign-off disputes.
- **Risk register** – Reviewed weekly in status meetings; turns worries into owned actions.
- **Budget & timeline** – Sponsor needs these to commit money; investors ask for them.
- **Success criteria** – Agreed *before* work starts, so nobody redefines success at the end.

## 3. Common junior-BA mistakes (and what we did instead)
1. **Accepting the goal as given.** "Simplify ordering" was converted to measurable objectives.
2. **Inventing precise targets with no baseline.** We labelled all targets as assumptions with a recalibration plan.
3. **Copying competitors' feature lists.** We used a scope principle: only what completes an order, moves a KPI, or is legally required.
4. **Treating the plan as sacred.** We challenged the 2-week development window (R-01) instead of silently documenting it.
5. **Multiple "A"s in a RACI.** Exactly one accountable role per row.
6. **Forgetting exception flows.** The question "who pays for cooked food that's cancelled?" exposed a major gap.
7. **Confusing project success with business success.** You can't prove business KPIs one week after launch.
8. **Ignoring non-software launch blockers.** Restaurants, riders and gateway activation can block launch more than code can.
9. **Presenting simulated or assumed data as fact.** Everything here is labelled.

## 4. How to defend decisions in an interview
Use **Decision → Evidence → Trade-off → Mitigation**:
> "We launched Android-first (**decision**) because Android dominates the Indian smartphone market and our timeline couldn't absorb App Store review risk (**evidence**). The trade-off is excluding iOS users in the pilot (**trade-off**), but we used a cross-platform framework so iOS could follow with low effort, and tracked iOS demand in the customer survey (**mitigation**)."

## 5. Interview Questions & Model Answers

**Q1. What is a project charter and who signs it?**
A charter formally authorises a project. It states the business case, objectives, high-level scope, budget, timeline, key stakeholders and the PM's authority. The **Sponsor** signs it. In FoodFlow it also recorded six open decisions so the Sponsor couldn't approve the budget without addressing them.

**Q2. How do you write a good problem statement?**
Describe the problem, who it affects, its impact and what success looks like, without naming a solution. For FoodFlow: unreliable fulfilment and poor economics for Tier-2 restaurants, riders and customers, not "we need a food app". I also mark each problem as a hypothesis until discovery validates it.

**Q3. The CEO says "make ordering simple". What do you do?**
Ask what "simple" means in observable terms (fewer steps? less time? fewer drop-offs?), find or estimate a baseline, and agree a SMART objective, e.g., ≥ 60% checkout conversion and ≤ 3 minutes from menu to order, within 4 weeks of launch.

**Q4. How do you identify stakeholders and decide how to engage them?**
Brainstorm everyone affected or influencing (internal, external, regulators, vendors), classify primary vs secondary, plot on a power/interest grid, then set a communication plan per quadrant. I also note collective power: riders individually have little power, but if they don't adopt, the business fails.

**Q5. What's the difference between a risk, an issue, an assumption and a constraint?**
Assumption: believed true but unproven (gateway live by Week 8). Risk: an uncertain event that could hurt objectives (activation delayed). Issue: a risk that has happened. Constraint: a fixed limit (12-week deadline). Every assumption should have a paired risk.

**Q6. Explain RACI. What's a common mistake?**
Responsible does the work, Accountable owns the outcome, Consulted gives input beforehand, Informed is updated afterwards. The usual mistake is having more than one A, or making the BA accountable for business sign-off. In FoodFlow the Ops Head is accountable for UAT; the BA coordinates.

**Q7. What do you do when the timeline seems unrealistic?**
Quantify it, raise it as a risk with evidence, and offer options rather than just complaining. I showed that Weeks 7–8 gave ~9 working days to build four interfaces, recommended iterative sprints from Week 5, and noted that scope must be thin. The Sponsor decides; I document the decision.

**Q8. How do you handle a sponsor who wants every competitor feature in the MVP?**
Agree a scope principle up front (needed to complete an order, moves a KPI, or legally required), run MoSCoW with effort estimates, show the iron-triangle trade-off (date and budget are fixed, so scope must flex), and keep a visible Phase 2 parking lot so ideas aren't "lost".

**Q9. How do you set KPIs for a product that doesn't exist yet?**
Use proxy baselines (partner data, surveys, competitor benchmarks), label targets as hypotheses, and plan to recalibrate after real data (e.g., first 4 weeks of pilot). Separate leading indicators (acceptance time) from lagging ones (repeat rate).

**Q10. What's the difference between project success and business success?**
Project success: delivered agreed scope on time, budget and quality. Business success: the product achieved its business objectives. You can deliver a project perfectly and still fail the business, e.g., the app works but no restaurants join.

## 6. Practice Exercises (do these before Gate 1 – they'll make your approval decision meaningful)
1. **Challenge one KPI.** Pick a target in FF-OBJ-001 you think is wrong. Write 3 sentences: why, what evidence you'd need, and a better target.
2. **Decide D-03 (COD) yourself.** Write a half-page recommendation using Decision → Evidence → Trade-off → Mitigation. Do you agree with my ₹800 cap?
3. **Find a missing stakeholder.** Is anyone missing from FF-STK-001? (Hint: think about who handles a rider road accident, or who owns restaurant menu photography.)
4. **Risk drill.** Write one new risk in cause → event → effect form, with P, I, owner and mitigation.
