# Phase 3 Learning Notes – The Business Requirements Document

| Document ID | FF-LEARN-P3 | Version | 1.0 | Created | 15-Dec-2026 |
|---|---|---|---|---|---|

## 1. What a BRD is (and isn't)

| Document | Answers | Main readers | FoodFlow ID |
|---|---|---|---|
| **BRD** – Business Requirements Document | *Why* are we doing this, and *what* does the business need? | Sponsor, business owners, finance, legal | FF-BRD-001 |
| **SRS / FRD** – Software Requirements Spec / Functional Req. Doc | *What* must the system do, exactly? | Developers, QA, architects | FF-SRS-001 (Phase 4) |
| **PRD** – Product Requirements Doc (product companies) | Problem, users, features, success metrics – often replaces BRD + parts of SRS | PM, design, engineering | – |
| **User stories** | Small, testable slices of value for a sprint | Dev team | Phase 4 |

**Rule of thumb:** if a sentence mentions screens, APIs, databases or buttons, it probably belongs in the SRS, not the BRD.

## 2. What makes a BRD "enterprise-grade"
1. **Document control:** ID, version, owner, approver, revision history, distribution list.
2. **Traceability:** every BR links back to an objective and a source, and forward to FRs (Appendix A).
3. **Business acceptance criteria:** how the *business* will know each BR is met.
4. **Business rules separated from requirements,** with owners and configurable defaults.
5. **Compliance section** written for advisors to confirm, not passed off as legal advice.
6. **Operating model:** who does what manually. Software alone never runs a business.
7. **Explicit open decisions and sign-off conditions,** so nobody signs under a false impression.
8. **Review log:** shows that stakeholders actually challenged it and how each comment was resolved.

## 3. How a BRD is reviewed and signed in real companies
1. **Draft (v0.x)** → informal check with each owner on their section (avoids surprises in the room).
2. **Structured walkthrough** → BA presents; reviewers comment; BA records, doesn't argue.
3. **Comment triage** → Accepted / No change / Deferred / Rejected, *each with a reason*.
4. **v1.0** → sent with a short sign-off email: what approval means, deadline, what to focus on.
5. **Chase politely,** escalate through the PM if the deadline passes.
6. **Baseline** → changes after this go through change control.

Sign-off is often an email reply or a tool approval (Confluence, Jira, DocuSign), not a wet signature. What matters is a dated, attributable record.

## 4. Decisions in this phase worth defending in interviews

| Decision | Defence (Decision → Evidence → Trade-off → Mitigation) |
|---|---|
| Rejected iOS at review (RC-07) | Android-first is supported by survey data (synthetic) and removes App Store review risk in launch week → excludes ~11% of users → cross-platform code makes iOS a later, cheap release |
| Deferred referral programme (RC-06) | New scope arrived after the requirements gate → the promo code already gives an acquisition lever, and referrals need fraud controls → logged as CRC-01 for change control, not refused outright |
| Added gig-worker social security (CR-08) | Finance flagged it; it directly reduces a thin margin → we don't have the legal answer yet → recorded as a risk and a sign-off condition before Gate 4 |
| Wrote 10 open decisions into §17 | The Sponsor approved Gates 1–2 without deciding them → building on silent assumptions causes rework → made them explicit sign-off conditions with a deadline |

## 5. Common junior-BA mistakes with BRDs
1. Copying the requirement register into a template and calling it a BRD (no AS-IS, TO-BE, rules, operating model).
2. Writing system design ("a dropdown with...") in the BRD.
3. Acceptance criteria that can't be tested ("fast", "easy").
4. Business rules hidden inside requirement sentences, so they can't be changed or owned.
5. Treating sign-off as a formality. A signature without understanding causes disputes later.
6. Arguing with reviewers in the walkthrough instead of logging and triaging comments.
7. Renumbering IDs without a mapping (we added Appendix B for exactly this reason).
8. Missing compliance until the end. In fintech-like flows (refunds, payouts, COD), compliance *is* scope.

## 6. Interview Questions & Model Answers

**Q1. What's the difference between a BRD and an SRS?**
The BRD captures why the project exists and what the business needs, in business language, for business approvers. The SRS translates that into precise system behaviour for developers and testers. In FoodFlow, BR-12 "unmissable order alerts" is in the BRD; "repeat the alert every 10 s until acknowledged, auto-cancel at 180 s" is SRS detail.

**Q2. What sections does a good BRD contain?**
Executive summary, background, problem, objectives, scope, stakeholders, AS-IS, TO-BE, business requirements with acceptance criteria, business rules, assumptions, constraints, risks, dependencies, success metrics, approval. I also add compliance, an operating model and open decisions, because those are where projects get surprised.

**Q3. How do you document the AS-IS for a brand-new business?**
Document how stakeholders work *today* without your product: restaurants on incumbent apps, riders waiting at counters, customers' current ordering. That's still the AS-IS. Your product changes it.

**Q4. A stakeholder raises a new feature during BRD review. What do you do?**
Log it, assess whether it's in the approved scope, and if not, record it as a change-request candidate with a reason. In FoodFlow the Sponsor asked for referrals; I deferred it to change control, explained that the promo code already covers acquisition, and flagged the fraud-control effort.

**Q5. How do you get stakeholders to actually read and sign the BRD?**
Brief each owner on their section first, run a structured walkthrough, send a short email saying what approval means and where each person should focus, set a deadline, and follow up. Never fabricate or assume approval.

**Q6. What are business acceptance criteria and how do they differ from test cases?**
They define how the business will judge that a requirement is met, e.g., "the amount shown before payment equals the amount charged in 100% of UAT orders". Test cases are the detailed steps QA uses to check it. One criterion usually produces several test cases.

**Q7. How do you handle requirements that depend on legal or regulatory interpretation?**
Write what you believe the obligation is, its business impact and the affected requirements, then mark it "to be confirmed by legal/tax". Make the confirmation a dependency with a date. A BA should never present a regulatory interpretation as fact.

**Q8. What do you do if the sponsor approves without deciding key issues?**
Make the gaps explicit: list the open decisions, the working assumptions the document relies on, and a deadline, and state that signing accepts the assumptions. That protects the project from rework and protects the BA from "you never told me".

## 7. Practice Exercises
1. **Write an executive summary** of the BRD in 120 words for an investor update. What do you leave out?
2. **Business rule drill:** write BRU-41 for what happens when a customer gives a wrong address and the rider can't find them after 10 minutes. Who bears the cost?
3. **Review like a CTO:** find one business acceptance criterion in §9 that is still hard to test, and rewrite it.
4. **Decide the open decisions:** reply with your decisions on D-01 to D-10. A BA who can recommend *and* argue a position is far more hireable than one who documents.
