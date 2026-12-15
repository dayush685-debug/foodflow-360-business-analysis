# Parts E and F – Scenario Questions (30) · Stakeholder Management (20)

| Document Control | |
|---|---|
| Document ID | FF-PORT-004E |
| Version | 1.0 |
| Author | Ayush Dubey |
| Date | 15-Dec-2026 |
| Status | Final |
| Part of | FF-PORT-004 Master BA Interview Preparation Package |

> **How to answer a scenario question:** clarify → find the real problem → options with trade-offs → recommendation → who decides → how you'd confirm it worked. Interviewers grade the *reasoning*, not a "correct" answer.
>
> **Honesty note:** FoodFlow's stakeholders, sessions and incidents are simulated (fictional names). Use them as "in my case study, I modelled…", never as workplace experience.

---

## Part E – Scenario Questions (30)

**E1. A stakeholder says, "Just build what the competitor has."**
- **Answer:** Ask which problem the feature solves for *our* users, and whether copying it supports our positioning. Separate table stakes (copy) from differentiators (invest) and things to avoid.
- **Example:** OTP login and live tracking are table stakes; transparent fees are the differentiator.
- **FoodFlow:** FF-COMP-001 §4 (copy vs not copy).
- **Avoid:** A feature-by-feature copy with no "why".

**E2. Two weeks before launch, a new competitor offers zero commission. What do you do?**
- **Answer:** Don't react on price by reflex. Model whether you could survive zero commission, and look for a position the competitor can't easily copy. Then give the sponsor options.
- **Example:** Unit economics showed zero commission was unsurvivable, so the recommended positioning became "most reliable and transparent".
- **FoodFlow:** D-12; FF-COMP-001 §5–6 (this arose in Phase 2, not pre-launch).
- **Avoid:** "Match the price."

**E3. Must scope is 142 % of capacity. What do you recommend?**
- **Answer:**
  1. Show the arithmetic.
  2. Lay out the options: simplify, add capacity, move the date, or cut scope, each with its cost and risk.
  3. Recommend a combination, and add a trigger to re-check the forecast.
- **Example:** Simplify some Must stories, defer the Should items to R1.1, add two contract developers, and set a Sprint 1 checkpoint.
- **FoodFlow:** FF-RPM-001 §3; D-13.
- **Avoid:** "The team will work harder."

**E4. Developers start building something not in the acceptance criteria.**
- **Answer:** Stop it politely. Ask where the request came from, check the impact, and route it to the PO or change control. Then fix the entry point that let it in.
- **Example:** An Ops lead messaged a developer directly for a leaderboard; it was caught at stand-up.
- **FoodFlow:** SC-02 (FF-SCR-001).
- **Avoid:** Shaming the developer.

**E5. A restaurant asks to see customers' phone numbers "for urgent calls".**
- **Answer:**
  1. Understand the need: urgent contact.
  2. Check the rules and privacy obligations.
  3. Offer a compliant alternative: masked calling or a support relay.
  4. Refuse the unsafe version clearly.
- **Example:** Refused, because it breaks a privacy rule; the need was met another way.
- **FoodFlow:** SC-06; BRU-40; D-10 (masked calling, fallback support-relayed calls).
- **Avoid:** Saying yes to keep the partner happy.

**E6. UAT is blocked because the business hasn't decided a rule.**
- **Answer:** Name the decision, its owner and its deadline. Write a one-page options paper, escalate it, and plan to re-run the blocked cases once it's decided.
- **Example:** Who bears food cost for grace-period cancellations.
- **FoodFlow:** D-16; UAT-43; FF-UCR-001 §8.
- **Avoid:** Inventing the business rule yourself.

**E7. A KPI drops sharply the day after launch.**
- **Answer:** Check the data first (definition, tracking, data delay). Then segment by time, zone, partner and cause. Separate software causes from operational ones before reacting.
- **Example:** No-rider alerts at dinner peak: only 19 of 42 riders were online. That's a supply problem, not a software one.
- **FoodFlow:** TKT-003; LL-15.
- **Avoid:** Assuming the system is broken.

**E8. Finance says the payment gateway settlement doesn't match your records.**
- **Answer:** Reconcile line by line. Classify each difference (timing, fees, refunds, tax). Find whether a rule is missing, then get the rule defined and automated.
- **Example:** The first settlement differed by ₹412. The gateway deducts GST on its fee for refunded payments as a separate line, and the reconciliation sheet didn't expect it. No money was lost.
- **FoodFlow:** TKT-008 (classified as a requirement gap; LL-14).
- **Avoid:** Calling it a "finance problem".

**E9. The sponsor wants a feature added the day before go-live.**
- **Answer:** Acknowledge it and quantify the risk: untested code, regression, launch date. Offer the next release or a configuration-only alternative. The sponsor decides with the facts in front of them.
- **Example:** Scheduled orders were requested during a sprint review and rejected for R1.0 and R1.1.
- **FoodFlow:** CHG-04.
- **Avoid:** Slipping it in quietly.

**E10. You discover a requirement contradicts a regulation.**
- **Answer:** Stop and confirm with legal or compliance. Raise it as a risk with an owner. Adjust the requirement. Compliance isn't negotiable through MoSCoW.
- **Example:** GST invoice dates must use IST. A UTC date on night orders made legal documents wrong.
- **FoodFlow:** UDEF-05 (Critical; fixed before go-live).
- **Avoid:** Treating legal output as cosmetic.

**E11. Users say the new system is "too slow", but tests passed.**
- **Answer:** Ask: which screen, which device, which network, when? Measure real-user percentiles. Compare with the NFR conditions; maybe the tests didn't match real conditions.
- **Example:** The Home screen p90 was 2.2 s on low-end phones, against a target of 2.0 s.
- **FoodFlow:** OI-02; TKT-013.
- **Avoid:** "Tests say it's fine."

**E12. A vendor outage breaks payments during peak hours.**
- **Answer:**
  - Check the specified fallback behaviour (pending-order timeout, customer messaging, alternative payment).
  - Communicate with partners.
  - Afterwards, review whether the requirements covered it.
- **Example:** A gateway incident delayed payment confirmations by 25 minutes. Orders resolved automatically within 15 minutes, and customers were shown a COD message.
- **FoodFlow:** TKT-005; BRU-27.
- **Avoid:** Assuming third parties never fail.

**E13. Your sprint velocity is fine but you're worried about the date.**
- **Answer:** Do the forecast arithmetic for the remaining scope. If there's a gap, write a decision paper now, not at the end.
- **Example:** A team averages 40 points a sprint with 200 points left and 4 sprints to go. Velocity is "on target", but there's a 40-point gap.
- **FoodFlow:** D-15 (33-point gap); LL-03.
- **Avoid:** Waiting for the next checkpoint.

**E14. A stakeholder rejects your requirement document in review.**
- **Answer:** Find out exactly what's wrong (content, level of detail, format, or a hidden disagreement). Fix the specifics, and agree how to review next time.
- **Example:** QA rejects vague performance wording, so you rewrite it with measurable thresholds.
- **FoodFlow:** Review log pattern in FF-BRD-RVW-001.
- **Avoid:** Taking it personally or defending every line.

**E15. You inherit a project with no documentation.**
- **Answer:**
  1. Talk to users and the team.
  2. Read the system, the tickets and the data.
  3. Document the AS-IS first, especially the rules.
  4. Build traceability for the most critical flows only.
  5. Prioritise by risk.
- **Example:** Start with the money flows and cancellation rules.
- **FoodFlow:** AS-IS process models (FF-PM-003) show the method.
- **Avoid:** Trying to document everything before helping.

**E16. Users want a feature that doesn't support any business objective.**
- **Answer:** Ask what problem it solves; maybe there's a hidden objective. If not, log it, prioritise it as Could or Won't, and explain why.
- **Example:** Customers tipping riders was parked as "Won't (this release)".
- **FoodFlow:** BR-30.
- **Avoid:** Dismissing users without a reason.

**E17. QA and a developer disagree on whether something is a defect.**
- **Answer:** Go back to the acceptance criterion. If the AC is clear, it's a defect or not. If it's ambiguous, it's a requirement gap, so the BA and the business decide and the AC is updated.
- **Example:** The restaurant statement net was off by the GST on refunds, because the AC didn't define it.
- **FoodFlow:** DEF-012 → DQ-20.
- **Avoid:** Letting whoever argues louder win.

**E18. Your sponsor approves everything without reading it.**
- **Answer:** It's a risk. Shorten what you send (one-page decision summaries) and ask for explicit decisions on specific questions, not a general "approve".
- **Example:** "Please choose A or B for D-14 by 24-Feb."
- **FoodFlow:** Decision papers in FF-UCR-001 §8. Every FoodFlow approval was simulated by one person (LL-16), which the portfolio says openly.
- **Avoid:** Treating a signature as understanding.

**E19. A rider-side requirement was missed until UAT.**
- **Answer:** Fix it if it's critical, add the AC, and trace it. Then ask why it was missed: no rider in the review? A workaround never written down?
- **Example:** A delivery app launches without a gate-code field, and drivers end up phoning customers at every apartment block.
- **FoodFlow:** UDEF-02, AC-039-05; the "workaround is a requirement" lesson (FF-UDL-001).
- **Avoid:** Blaming testers.

**E20. Two departments give you different definitions of the same metric.**
- **Answer:** Write both down, show where they diverge using sample data, and agree one definition with an owner. Publish it in a KPI dictionary.
- **Example:** "Cancellation rate": all cancellations, or restaurant-caused only? Track both, with separate names.
- **FoodFlow:** KPI-04 (restaurant cancellation) vs KPI-08 (total, by cause), FF-OBJ-001.
- **Avoid:** Picking one silently.

**E21. Launch is tomorrow and a High defect is still open.**
- **Answer:** Assess its impact on money, legal output, safety and the core flow. Check for workarounds. Present go / conditional go / no-go to the decision owner with a recommendation.
- **Example:** Conditional go into UAT, with the High defect tied to a finance decision and a date.
- **FoodFlow:** DEF-012; FF-TER-001 §1.
- **Avoid:** Making the go/no-go call yourself.

**E22. Ops wants something that would increase support calls.**
- **Answer:** Bring both sides together with data on how often it happens and what it costs. Look for a design that serves both, then escalate if needed.
- **Example:** Address edits by customers after payment cause rerouting chaos, so only Ops may edit, within limits.
- **FoodFlow:** BRU-46; CHG-02.
- **Avoid:** Optimising for one team only.

**E23. You realise one of your own documents has wrong numbers.**
- **Answer:** Correct it openly, version it, tell the people who rely on it, and fix the process that let it happen (for example, generated counts instead of typed ones).
- **Example:** A final audit found stale counts in the SRS document map and fixed them in v1.3.
- **FoodFlow:** FF-FINAL-AUDIT-001 (real); LL-06.
- **Avoid:** Fixing it quietly.

**E24. A stakeholder keeps changing their mind.**
- **Answer:**
  - Record each decision with its date and reason.
  - Show the cost of each change.
  - Ask what new information caused it.
  - Agree a decision point after which changes go through change control.
- **Example:** Use the change register to show the cumulative impact.
- **FoodFlow:** FF-CHG-001.
- **Avoid:** Complaining about the stakeholder to others.

**E25. You have to recommend build vs buy for a component.**
- **Answer:** Compare cost, time, fit to requirements, compliance, lock-in and ownership. Recommend the option that protects the differentiator and buys the commodity parts.
- **Example:** Buy maps, SMS and payments; build dispatch timing, the differentiator.
- **FoodFlow:** The integration choices in FF-SRS-001 §3.3 and §8.
- **Avoid:** A preference without criteria.

**E26. Partners dispute a payment calculation.**
- **Answer:** Reproduce it with the rule and the worked examples. If the system applied the rule correctly, explain it; if not, it's a defect. If the rule itself is unfair or unclear, raise it with the rule owner.
- **Example:** A rider disputes a ₹150 COD shortfall deduction, so check it against the variance rule (flag, rider acknowledges, deduct only the variance).
- **FoodFlow:** TKT-010; BRU-49; D-14.
- **Avoid:** Taking a side before the facts.

**E27. The data needed for a KPI isn't being captured.**
- **Answer:** Make event capture a Must requirement from day 1, specify the events and timestamps, and test that each KPI can be calculated before launch.
- **Example:** A retailer launches a loyalty scheme but never logs redemptions by store, so it can't tell whether the scheme works.
- **FoodFlow:** BR-25; US-056; UAT confirmed all 12 KPIs calculable (PSC-09).
- **Avoid:** Planning measurement after launch.

**E28. A senior stakeholder wants their idea prioritised over a Must.**
- **Answer:** Use transparent criteria (value, risk, compliance, dependency). Show what would move out to make room. Let the sponsor decide with the trade-off visible.
- **Example:** A VP wants a new export ahead of a regulatory fix. The scoring shows the regulatory item wins on compliance risk, and the VP sees why.
- **FoodFlow:** Weighted scoring in FF-RPM-001 §1.
- **Avoid:** Ranking by seniority.

**E29. Your bank payout file is rejected for some rows.**
- **Answer:** Fix the immediate rows. Then add validation at the point of data entry and a check before the file is generated. It's a missing requirement, not just bad luck.
- **Example:** 1 of 42 rider payout lines was rejected for a wrong IFSC code, so an IFSC format check was added to the change list.
- **FoodFlow:** TKT-011; CHG-13.
- **Avoid:** Fixing data by hand every week.

**E30. You're asked: "Is the product ready to go live?"**
- **Answer:** Answer against the agreed criteria: exit criteria, open defects by severity, decisions pending, residual risks, operational readiness. Give a recommendation, conditions included. The decision belongs to the business owner.
- **Example:** "Ready, with two conditions: Finance confirms tax rates by Tuesday, and Support has accepted the workaround for the one High defect."
- **FoodFlow:** FF-PRA-001, FF-GLA-001 (simulated approval).
- **Avoid:** A yes or no without evidence.

---

## Part F – Stakeholder Management (20 Questions)

**F1. How do you identify stakeholders?**
- **Answer:**
  - Ask who funds it, who uses it, who builds it, who supports it, who regulates it and who's affected.
  - Check org charts, processes, contracts and vendors.
  - Ask every stakeholder "who else should I talk to?"
- **Example:** For a payroll system: employees, HR, Finance, line managers, IT, the bank, auditors, the tax authority and unions.
- **FoodFlow:** 21 stakeholders, from the sponsor to Google Play and regulators (FF-STK-001 Part B).
- **Avoid:** Listing only internal departments.

**F2. Explain the power/interest grid.**
- **Answer:** It sorts stakeholders by power and interest:
  - Manage closely (high/high)
  - Keep satisfied (high power)
  - Keep informed (high interest)
  - Monitor (low/low)

  It decides how much and how you engage.
- **Example:** A regulator has little day-to-day interest but great power. Keep them satisfied with compliance evidence, not weekly status reports.
- **FoodFlow:** FF-STK-001 A.2. Customers and riders have low individual but high *collective* power, so they're treated as manage-closely during discovery.
- **Avoid:** Treating the grid as fixed; positions change.

**F3. How do you engage a stakeholder who is resistant?**
- **Answer:** Understand what they fear losing (control, workload, status). Involve them early, use their expertise, show how the change helps them, and use evidence.
- **Example:** The CTO moved from neutral to supportive through early feasibility reviews.
- **FoodFlow:** STK-03 engagement plan (simulated).
- **Avoid:** Going around them to their boss first.

**F4. What's a RACI matrix, and what's the most common mistake?**
- **Answer:** For each activity: Responsible, Accountable, Consulted, Informed. The most common mistake is several A's on one activity, or none.
- **Example:** The BA is Responsible for the BRD; the sponsor is Accountable for approving it.
- **FoodFlow:** FF-RACI-001.
- **Avoid:** Making the BA accountable for business decisions.

**F5. How do you communicate with an executive vs a developer?**
- **Answer:**
  - Executive: decision needed, options, impact on money and time, on one page.
  - Developer: exact rules, examples, edge cases, IDs.

  The same fact, framed differently.
- **Example:** A CFO hears "this costs ₹66,000 and protects the launch date". A developer gets "search starts at food-ready time minus travel time minus a 2-minute buffer; here are three worked timelines".
- **FoodFlow:** D-15 (FF-SRN-001 §3) for the sponsor; RCD-01 (FF-RCD-001) for developers.
- **Avoid:** Sending the 80-page SRS to the sponsor.

**F6. How do you manage conflicting priorities between two senior stakeholders?**
- **Answer:** Make the conflict explicit and link it to shared objectives. Bring a shared fact base and escalate to the common decision-maker with options.
- **Example:** Restaurants want lower commission; Finance needs revenue. The unit-economics model is the shared fact base.
- **FoodFlow:** FF-STK-001 Part C tensions.
- **Avoid:** Shuttle diplomacy with different stories for each side.

**F7. How do you handle a stakeholder who goes directly to developers?**
- **Answer:** Speak to them privately. Acknowledge the urgency, explain the single entry point and why it protects *their* delivery date. Agree a fast path for genuine urgent items.
- **Example:** "I know it's urgent. If it comes through me, I can protect it from being dropped when the sprint gets tight."
- **FoodFlow:** SC-02; the retrospective rule "please raise it with the PO/BA".
- **Avoid:** Escalating publicly first.

**F8. How do you build trust with a new stakeholder group?**
- **Answer:** Turn up where they work, listen first, play back what you heard accurately, and deliver small promised things on time.
- **Example:** Visiting restaurants at peak time rather than inviting them to an office meeting.
- **FoodFlow:** Peak-hour observation plan (FF-IQ-001 §2).
- **Avoid:** Asking for their time without showing what they get back.

**F9. What do you do if a key stakeholder is unavailable?**
- **Answer:** Find a delegate with real authority, use asynchronous decisions with deadlines, and escalate the risk if a decision blocks the timeline.
- **Example:** A Finance decision pending for weeks blocks UAT cases.
- **FoodFlow:** LL-02 (D-14/D-16 decided the day before launch).
- **Avoid:** Proceeding on assumption without recording it.

**F10. How do you say "no" to a stakeholder?**
- **Answer:** "Not now, and here's why", with the impact, an alternative and a path (next release, change request). Separate the person from the request.
- **Example:** Dark mode: "Deferred to Phase 2; requests go through the PO."
- **FoodFlow:** SC-03.
- **Avoid:** "That's out of scope", full stop.

**F11. How do you keep stakeholders informed without overloading them?**
- **Answer:** A communication plan: who gets what, how often, through which channel. Status for most people; decisions only for the decision-makers.
- **Example:** Everyone gets a weekly one-line RAG (red/amber/green) status, Finance gets a fortnightly detailed review, and the sponsor gets decision memos only.
- **FoodFlow:** Communication column in FF-STK-001 Part B (weekly steering, fortnightly Finance review…).
- **Avoid:** One giant email to everyone.

**F12. How do you handle a stakeholder who disagrees with your recommendation?**
- **Answer:** Listen for new information. Update your recommendation if it's warranted; if not, record both views and let the decision owner choose. Then support the decision.
- **Example:** Restaurants vs the customer panel on grace-period food costs; both positions were recorded.
- **FoodFlow:** DIS-01; D-16.
- **Avoid:** Re-arguing after the decision.

**F13. How do you involve end users who aren't part of the organisation?**
- **Answer:** Panels, interviews, surveys, observation and UAT with real users, with consent and fair compensation for their time.
- **Example:** A bank tests a new app with 10 real customers of different ages, each given a voucher for their time.
- **FoodFlow:** UAT panel: 5 customers, 3 restaurants, 5 riders (simulated).
- **Avoid:** Using internal staff as proxies for customers.

**F14. How do you know engagement is working?**
- **Answer:** Track the current vs desired engagement level per stakeholder. Signs it's working: attendance, quality of feedback, how quickly decisions come back.
- **Example:** A stakeholder who used to skip reviews now sends comments before the deadline.
- **FoodFlow:** "Current → Desired" column in FF-STK-001.
- **Avoid:** Measuring engagement by the number of meetings.

**F15. What's the role of a BA in a steering committee?**
- **Answer:** Prepare decision papers, present the analysis and impact, record decisions and actions. Not to make the decisions.
- **Example:** "Option A costs ₹X and keeps the date; option B costs nothing and slips two weeks." Then record the decision and the reason.
- **FoodFlow:** Gate reviews and decision papers (D-13, D-15).
- **Avoid:** Using steering meetings for status only.

**F16. How do you handle a stakeholder who gives vague requirements?**
- **Answer:** Use examples and scenarios ("show me the last time…"), make it measurable ("how fast is fast?"), and play it back in writing.
- **Example:** "Riders shouldn't waste time" became timed assignment, wait capture and possible compensation.
- **FoodFlow:** BR-18, BR-25, BR-29 (FF-BRR-001).
- **Avoid:** Writing vague words into the document.

**F17. How do you manage expectations about what the first release will contain?**
- **Answer:** Publish the out-of-scope list and release plan early, repeat them at every review, and tie every new request to R1.1 or later.
- **Example:** A one-page "In R1 / Next / Not planned" list, shown at every demo.
- **FoodFlow:** FF-SCOPE-001; 13 Should stories deferred to R1.1 (D-13).
- **Avoid:** Letting people assume "it's coming".

**F18. Tell me about a time you influenced without authority.**
- **Answer:** STAR. Use evidence and options, not position.
- **Example:** In the case study, I used forecast arithmetic to show a 33-point gap that a passed velocity check had hidden, and got options decided before the deadline.
- **FoodFlow:** D-15 (simulated decision; real analysis).
- **Avoid:** Inventing a workplace story.

**F19. How do you manage vendors as stakeholders?**
- **Answer:** Requirements and SLAs in writing, early onboarding for long lead times, monitored quotas and costs, and fallback plans.
- **Example:** Start payment-gateway onboarding early, because merchant KYC can take weeks.
- **FoodFlow:** STK-16/17; gateway onboarding started in week 2 (R-05); maps API call cap (NFR-PERF-05).
- **Avoid:** Treating vendors as "IT's problem".

**F20. What would you do differently in stakeholder management next time?**
- **Answer:** Be specific and honest.
- **Example:** Get money-rule decisions (who pays in edge cases) before system test, not at launch. Have more than one person approve gates: in the case study, one person did (LL-16).
- **FoodFlow:** LL-02, LL-16.
- **Avoid:** Answering "nothing".
