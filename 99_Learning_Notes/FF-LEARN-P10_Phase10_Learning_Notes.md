# Phase 10 Learning Notes – User Acceptance Testing

| Document ID | FF-LEARN-P10 | Version | 1.0 | Owner | Ayush Dubey (study notes, AI-assisted) |
|---|---|---|---|---|---|

> The UAT strategy and plan are real BA work. The session, participants, feedback and results are **[SIMULATED]**. In an interview, say: *"I designed and documented a simulated UAT to practise facilitation, triage and sign-off."*

## 1. What UAT Is (and Is Not)
| | System test | UAT |
|---|---|---|
| Question | Did we build it right? | Did we build the right thing, and can people use it for their real work? |
| Owner | QA | **The business** (here: Vikram, Ops) |
| Judged against | Acceptance criteria and rules | Business acceptance criteria (BRD §9) and the user's own goal |
| Typical finds | Logic, boundaries, integration | Real devices, real habits, the user's *next step*, undecided policy |

**UAT is not a second system test.** If UAT finds many logic defects, system testing failed. In FoodFlow, every UAT defect was of a kind only real use reveals:
- a restaurant tablet that sleeps;
- a landmark the rider needs;
- an export that Finance totals in Excel;
- a filter that must survive a whole shift;
- an invoice issued after midnight.

## 2. Why Each Deliverable Exists
| Deliverable | Why it exists | What goes wrong without it |
|---|---|---|
| UAT Strategy | Agrees *what acceptance means* before anyone tests | Sign-off becomes a negotiation on the last day |
| UAT Test Plan | People, devices, days and triage rules | Users wait around; fixes clash with the freeze |
| UAT Scenarios | Business outcomes the business will sign | Testing drifts into button-checking |
| UAT Test Cases | Repeatable, traceable to BRs | No proof that every Must BR was accepted |
| Feedback Register | Every comment, classified | Requests are lost, or slip into scope |
| UAT Defect Log | Same triage as system test, with business criticality | "It's terrible!" decides priority instead of impact |
| Completion Report | Honest result against exit criteria | Unmet criteria are hidden |
| Sign-Off Document | A formal, conditional, dated decision by the right person | "They said it was fine" is not an approval |

## 3. Critical vs Cosmetic
Four levels, judged by **business impact**, not by how upset the user is:
- **Critical:** stops a core process, or touches money, legal output, safety or personal data, with no workaround. Fix before sign-off. Example: UDEF-01 (missed orders), UDEF-05 (invoice date).
- **Major:** works only with a significant workaround. Fix before go-live or accept formally. Example: UDEF-04 (filter lost).
- **Minor:** easy workaround. Hypercare. Example: UDEF-08 (double tap).
- **Cosmetic:** no effect on the task. Backlog. Example: UDEF-06 ("Recieved").

**Trap:** a typo on every screen *feels* big and a wrong date on one invoice *feels* small. The invoice date is Critical, because it is a legal document.

## 4. Handling Stakeholder Disagreement
FoodFlow example: restaurants want payment for food already started when a customer cancels within the 60 s grace period. Customers and Support defend the free minute.
1. **Don't decide in the room, and don't take sides.** Record both positions word for word.
2. **Find the interests behind the positions:** not losing money; a safe undo.
3. **Go back to agreed objectives and rules.** Was this ever decided? (No: D-16, open since Phase 7.)
4. **Bring facts:** 2 of 48 UAT orders; cost per option.
5. **Write options with impact on every group,** plus a recommendation.
6. **Escalate to the decision owner** (RACI) with a deadline.
7. **Close the loop** with everyone, including the side that "lost".

**Settle with evidence when you can.** DIS-03: riders asked for Hindi now. All five completed every task in English, so the BA kept the agreed R1.1 plan and added a Hindi reference card. Escalating it would have reopened a Gate 4 decision for no new reason.

## 5. "Blocked by Decision" – The Most Useful Status in This Phase
UAT-36 and UAT-43 work technically, but nobody can say what the *right* result is, because D-14 and D-16 were never decided. Marking them **Passed** would sign off behaviour the business never chose. Marking them **Failed** would blame the developers. **Blocked – decision** puts the problem where it belongs: with the decision owner.

## 6. Conditional Sign-Off
A conditional sign-off is legitimate **only if** every condition has:
- an owner;
- a deadline before go-live;
- a clear consequence if it is missed (here: the sign-off lapses and Gate 11 doesn't proceed).

Without these, "conditional" just means "approved, and we'll forget the conditions".

## 7. What Phase 10 Taught
- **Workarounds are requirements.** CHG-06 was deferred because "the landmark field will do". Nobody wrote that down as acceptance criteria, so nobody tested it (UDEF-02).
- **Test on the user's device, set up as they use it.** One visit to a kitchen in Week 9 would have caught UDEF-01.
- **Open decisions don't stay small.** D-14 and D-16 were "due Sprint 2/S3"; they became blocked UAT cases and the main condition on go-live.
- **Positive feedback is evidence.** It shows the discovery findings were right (price transparency, one-tap stock, offer details). Use it in the benefits story.

## 8. Junior Mistakes
1. Running UAT as "QA does it again, with users watching".
2. Helping participants through tasks, which hides the usability problems UAT is meant to find.
3. Arguing with feedback in the room, or promising features ("we'll add that").
4. Letting UAT requests into the release during a code freeze.
5. Classifying by the participant's emotion instead of impact.
6. Marking undecided behaviour as Passed to reach 100 %.
7. Writing a sign-off with conditions that have no owner or date.
8. Faking signatures, or presenting simulated acceptance as real.

## 9. Interview Questions and Model Answers
1. **How is UAT different from system testing?** System test verifies against the specification; UAT validates that real users can do their real work. In my case study I designed UAT around users' own devices, production timers and the BRD business criteria. The sessions were simulated.
2. **Who should sign off UAT?** The business owner and the sponsor, not QA or the BA. The BA prepares the evidence and the recommendation.
3. **A user says a feature is missing. What do you do?** Log it and check the baseline. If it's agreed and missing, it's a defect. If it's silent, it's a gap. If it's new, it's a change request. If it's planned or out of scope, reply with the reason. Never promise in the room.
4. **How do you tell critical from cosmetic?** By business impact and workaround: money, legal, safety, data and the core flow are critical. Appearance-only issues are cosmetic. The invoice date was critical; a typo was cosmetic.
5. **Two stakeholder groups disagree in UAT. What do you do?** Record both positions, find the interests, bring data, write options and escalate to the decision owner with a deadline. Settle it yourself only when evidence settles it.
6. **Can you sign off with open issues?** Yes, conditionally, if each condition has an owner, a deadline before go-live and a consequence. Minor and cosmetic issues can go to hypercare with the business's agreement.
7. **What did you learn from your UAT?** Workarounds named in deferral decisions must become acceptance criteria. Policy decisions must be chased before the test window, or they turn into blocked tests.
8. **How did you recruit UAT participants?** I reused the discovery participants: the people whose needs shaped the requirements judged whether they were met.

## 10. Exercises
1. Re-classify UFB-17 (30-second offer window) as if 3 of 5 riders had missed offers in UAT. What changes, and who decides?
2. Write the decision paper for D-16 on one page: options, cost per week at 1,000 orders/day, effect on each group.
3. UDEF-02 was fixed during a code freeze. Write the three questions the CTO should answer before agreeing.
4. Draft the message to the rider panel explaining the D-14 outcome, for each of options A and B.
5. Which of the 46 UAT cases would you drop if UAT had only one day? Justify with business risk.
