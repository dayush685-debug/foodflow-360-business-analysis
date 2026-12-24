# Phase 6 Learning Notes – Wireframing and UI/UX (the BA's role)

| Document ID | FF-LEARN-P6 | Version | 1.0 | Owner | Ayush Dubey (study notes, AI-assisted) |
|---|---|---|---|---|---|

## 1. What a BA Does in Design (and doesn't)
The UX designer owns **how it looks and feels**. The BA owns **whether the design meets the requirements**. In practice the BA:
- turns stories and flows into a **screen inventory** so nothing is forgotten;
- makes sure every rule shows up on screen (timers, limits, refund amounts, who sees what);
- annotates wireframes with AC/rule IDs so developers and QA know *why* each element exists;
- runs the review, logs feedback and protects scope: new ideas become deferred items or CRs, not silent additions.

A junior BA often tries to *design* (picking colours, fonts). A strong BA asks: *"Where on this screen does the customer learn the refund amount before cancelling?"*

## 2. The Eight Phase 6 Deliverables and Why Each Exists
| Deliverable | Question it answers | Who uses it |
|---|---|---|
| Screen inventory | Which screens exist? Is every story covered? | PO, devs (estimation), QA |
| Navigation structure | How do users get from A to B? What does Back do? | UX, devs |
| Low-fi wireframes | What is on each screen, and in what priority? | Everyone in review |
| High-level layouts | Which templates and components do we build once? | Devs, UX (hi-fi) |
| Interaction specs | What happens on tap, on timeout, on error? | Devs, QA |
| Review checklist | Did we check coverage, rules, usability, accessibility, legal? | BA, QA, approver |
| Feedback register | What did reviewers say, and what did we decide? | PO, BA (scope control) |
| Approval document | What exactly is being approved, with which conditions? | Sponsor (formal gate) |

## 3. Key Concepts
- **Low-fidelity on purpose.** Grey boxes keep the review on content and flow. Show colours too early and the meeting becomes a debate about blue vs green.
- **Annotations are the BA's signature.** A wireframe without annotations is a picture. With "AC-019-03, BRU-23" it becomes a testable specification.
- **States, not just screens.** Every screen has loading, empty, error, offline and no-permission states. Missing states are the most common source of "the dev built something weird" defects.
- **Templates scale the design.** 8 templates covered 60 screens, so only 31 needed drawing.
- **Feedback dispositions.** Accepted / Deferred / Rejected / Open, each with a reason. "We'll look at it" is not a disposition.

## 4. What Phase 6 Caught (real findings from this phase)
| Finding | Type | How it was found |
|---|---|---|
| Delivery OTP length conflicted with the login OTP rule | Rule conflict → BRU-19 v1.2 | Drawing the OTP boxes forced a decision on the number of digits |
| ADM-A03 sample showed "no rider" while a rider was assigned | Data inconsistency | Visual render check |
| Checklist summary said 46 checks; there were 40 | Self-review error | Counted by script before submitting |
| Placeholder references "AC-010-x" | Traceability gap | Search before submission |
| US-047 missing from the inventory | Coverage gap | Script comparing the inventory with the story list |

The lesson: **verify your own documents mechanically** (scripts, renders, counts). Reviewers lose trust in a whole document after finding one wrong total.

## 5. Junior Mistakes
| Mistake | Better practice |
|---|---|
| Designing only the happy path | Wireframe the failure screens (S09x, SX3, D11) and every disabled state with its reason |
| Adding every stakeholder idea | FB-03 carousel deferred, FB-12 comparison claim rejected, each with a reason |
| "The designer will figure out the rules" | Rules are annotated on the screen they affect |
| Claiming usability testing happened | Our review is labelled SIMULATED, with an action (FB-A1) to do a real walkthrough |
| Approving "the designs" vaguely | FF-UX-008 lists exact documents, versions, conditions and open items |

## 6. Interview Questions and Model Answers
1. **What is the BA's role in UI/UX design?**
   Make sure the design meets the requirements. I build the screen inventory from the stories, annotate wireframes with acceptance criteria and rules, specify interactions and states, run the design review, and control scope through the feedback register. The designer owns the visual and interaction quality.
2. **Low-fidelity vs high-fidelity: when do you use each?**
   Low-fi early, to agree content, flow and priority cheaply. Hi-fi once structure is approved, for visual design and usability testing. Going to hi-fi too early wastes design time on screens that change.
3. **How do you make sure no screen or requirement is missed?**
   A screen inventory traced to stories, plus a coverage check in both directions: every user-facing story has a screen, and every screen has a story. I ran it as a script and found one missing story.
4. **A stakeholder wants a feature in the design review that isn't in scope. What do you do?**
   I log it, assess its value, effort and risk, and give a clear disposition: defer it with a target release, raise a change request, or reject it with a reason. For example, the Sponsor's "you save ₹X vs competitors" message was rejected because of misleading-claim risk.
5. **What are interaction specifications, and why aren't wireframes enough?**
   Wireframes are static. Interaction specs define what happens on tap, on timeout, on error, and what each state looks like. Developers otherwise guess these, and the guesses become defects.
6. **How do you handle a conflict found during design, such as two rules disagreeing?**
   I raise it, propose a resolution with the rule owner (the CTO for the OTP format), update the rule catalogue version, and record the change for approval at the gate. I never fix it silently in the design.
7. **How do you document design approval?**
   With an approval document that lists exact versions, criteria met, conditions and open items with owners and dates, and the approvers. Visual design is approved separately later.

## 7. Exercises
1. Pick CUS-S15 (Orders, not wireframed). Using template M1, sketch it on paper and annotate it with US-021 and FB-04.
2. Write the interaction spec for the "Report undeliverable" button (RID-D11): trigger, response, validation and rule.
3. Give a disposition with a reason for this feedback: "Restaurants want to chat with customers inside the app."
4. Find one more heuristic weakness in the wireframes and log it as FB-16.
