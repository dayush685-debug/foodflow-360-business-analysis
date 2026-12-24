# Phase 12 Learning Notes – Post-Launch Support and Project Closure

| Document ID | FF-LEARN-P12 | Version | 1.0 | Owner | Ayush Dubey (study notes, AI-assisted) |
|---|---|---|---|---|---|

> The pilot week did not happen. In an interview, say: *"In my case study I designed the post-launch monitoring, SLA and closure pack, and simulated a hypercare week to show how I'd evaluate it."* Never present the KPI figures or tickets as real results.

## 1. What a BA Does After Launch
| BA activity | Why the BA (not only Ops or IT) | FoodFlow example |
|---|---|---|
| Read tickets as **requirement evidence** | Every ticket either confirms a rule, reveals a gap, or needs explaining | TKT-010 proved BRU-49 works; TKT-019 revealed no late-delivery rule (D-19) |
| Compare KPIs with the objectives, honestly | The BA wrote the objectives and knows their windows and assumptions | 7 days can't judge an 8-week objective (FF-KPI-001 §4) |
| Re-rank the backlog with evidence | Pre-launch priorities were guesses | Promo codes moved down; Hindi and KPI dashboard up (FF-MNT-001 §4) |
| Close the project formally | Somebody must say what was delivered, what wasn't, and who owns what is left | FF-PCR-001 §9 |
| Hand the living documents to owners | Otherwise the rules catalogue rots in a month | FF-MNT-001 §8 |

## 2. Why Each Deliverable Exists
| Deliverable | The question it answers | Used by |
|---|---|---|
| Post-Launch Monitoring Plan | What do we watch, how often, and what does each reading trigger? | Ops, CTO, PO |
| Issue & Support Ticket Register | What went wrong or was asked, and what does it tell us about the requirements? | Support, PO, BA |
| SLA Documentation | What service can each party rely on, and how is it measured? | Business, tech team, partners, vendors |
| Maintenance Plan | Who looks after it from Monday, what work is waiting, at what cost? | PO, CTO, Finance |
| Business KPI Review | Are we heading toward the objectives, and how sure can we be? | Sponsor |
| Project Closure Report | Did the project deliver what it promised? What is left and who owns it? | Sponsor, PMO, auditors |
| Final Deliverables Checklist | Does everything promised exist? | PM, PMO |
| Client Feedback Report | How did the client experience the product and the project? | BA, PM, next project |
| Lessons Learned | What will we do differently, specifically? | Next project team |
| Final Project Sign-Off | Does the Sponsor formally accept closure and transfer? | Sponsor, Finance (release of budget and team) |

## 3. Key Concepts
**Project success vs product success.** Project: on time, on budget, agreed scope and quality (judged at closure). Product: business objectives (judged weeks or months later). Most closure reports blur them. FoodFlow's committed at Gate 1 to report only early signals (FF-SUCCESS-001 §3).

**Hypercare.** A fixed period after go-live with extra support, faster response and the project team still present. It ends with a deliberate handover, not by drifting into BAU.

**SLA vs OLA vs partner commitments.** SLA: a promise to a customer, often with penalties. OLA (operational level agreement): between internal teams. Partner commitments (payout days, refund timing) are business rules. Vendor SLAs limit what you can promise: you can't promise 99.9 % on top of a 99.5 % vendor without a fallback.

**Severity vs priority (again).** Severity = business impact (set by rules). Priority = order of work (set by the PO). A typo has low severity; it can still be high priority if it is on the payment screen.

**Leading vs lagging indicators.** In week 1, only leading indicators (acceptance time, assignment time, payment success) mean much. Lagging ones (repeat rate, margin) need their full window.

**Planned vs actual.** Compare against the **baseline that was approved**, not the original wish. FoodFlow's budget comparison uses the Gate 4 re-baseline, and still shows the Gate 1 figure for transparency.

## 4. What Phase 12 Taught
1. **"Under budget" can be misleading.** FoodFlow is 3.6 % under only because contingency was not all used; people cost rose 2.5 %. Say what drives the variance.
2. **A missing rule becomes a missed SLA.** The only SLA miss (TKT-019) happened because Support had no rule to apply.
3. **Registrations are not capacity.** 42 riders verified, 19 online at peak. Launch criteria should measure capacity when it is needed.
4. **A "partly met" criterion is not a failure if it was decided openly**, but the criterion document should have been changed when the decision was made (LL-05).
5. **Real vs simulated lessons must be separated.** Interviewers value the real ones (LL-01, 03, 06, 07, 08, 16) most, because you can show the evidence.

## 5. Junior Mistakes
| Mistake | Why it hurts | FoodFlow practice |
|---|---|---|
| Declaring business objectives "achieved" after a week | Loses credibility when month-2 numbers arrive | FF-KPI-001 §4 says "cannot judge" |
| Treating the ticket register as an IT log | Misses the requirement gaps hidden in it | Every ticket linked to a rule, story or decision |
| Writing "communication could be better" as a lesson | Nobody can act on it | Each lesson has cause, action, owner, place applied |
| Closing without named owners for open items | Items vanish after the team leaves | FF-PCR-001 §9 table with owners and dates |
| Promising partners more than vendors guarantee | Broken promises you cannot control | FF-SLA-001 §5 |
| Reporting only good feedback | Sponsor stops trusting the report | Q4 (decisions too late) scored 3.2 and is reported first in §5 responses |

## 6. Interview Questions and Model Answers
1. **How do you know a project was successful?** I separate project success (scope, time, cost, quality, against the approved baseline) from product success (business KPIs over their own window). In my case study the project met 7 of 9 criteria, 2 with deviations decided at gates, and I explicitly did not claim the business objectives after one week.
2. **What goes into a closure report?** Planned vs actual for every success criterion, schedule, budget and scope; quality through the lifecycle; handover evidence; unresolved issues with owners; open risks; future opportunities; recommendation. Plus what is real vs assumed.
3. **What does a BA do during hypercare?** Reads every ticket as requirement evidence: rules working, gaps, training needs. Keeps the monitoring plan and KPI sheet, tunes alert thresholds with Ops, and re-ranks the backlog with real data.
4. **How do you write a useful lesson learned?** What happened, impact, root cause, specific action, owner, and where it's applied. For example: decision requests now carry a deadline tied to the build date and a default if missed, after two policy decisions arrived the day before launch.
5. **What is an SLA, and how is it different from an OLA?** An SLA is a measurable service commitment to a customer, sometimes with credits. An OLA is between internal teams. A BA makes sure targets are measurable, exclusions are defined, and that the business doesn't promise more than its vendors and fallbacks support.
6. **The Sponsor wants to say the pilot "succeeded" after week one. What do you do?** Show what the data can and can't support: leading indicators on track, two weak spots, lagging objectives not measurable yet. Offer a wording such as "launched on time and on budget; early operating signals positive; business results due at week 8".
7. **How do you prioritise the backlog after launch?** Re-rank with evidence: tickets, KPIs, feedback, safety first. Size it against real capacity. In FoodFlow, promo codes moved down because the week-1 problem was supply, not demand.
8. **What would you hand to the Product Owner on your last day?** A start-here list, the living documents with owners and update rules, the open items with owners and dates, and the decision calendar.

## 7. Exercises
1. Using FF-KPI-001 §3, recalculate KPI-08 excluding day 1. Does the status change? What would you tell the Sponsor?
2. Draft D-19 (late-delivery compensation) as a decision paper with three options, costs from FF-OBJ-001 unit economics, and a recommendation.
3. TKT-009 was a production configuration error. Write two requirements (one NFR, one process requirement) that would have prevented it.
4. Rewrite LRC-02 so it would have caught the rider supply problem before launch.
5. Find one count in any FoodFlow document that is not generated or script-checked, and verify it by hand.
