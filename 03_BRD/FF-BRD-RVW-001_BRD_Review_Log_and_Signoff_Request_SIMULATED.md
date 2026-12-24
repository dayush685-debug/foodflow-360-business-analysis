# BRD Review Log & Sign-off Request

> ## ⚠ SIMULATED REVIEW
> The walkthrough and every comment below are **role-played**. Reviewers are fictional. The log shows how review comments are captured, decided and traced into the next BRD version. Comment RC-14 records a genuine error corrected while the draft was being checked. It did not come from an external reviewer.

| Document Control | |
|---|---|
| Document ID | FF-BRD-RVW-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: RC-14 source, sign-off labels (QI-02, 15). Before that: v1.0 |
| Owner | Ayush Dubey, Business Analyst |
| Document reviewed | FF-BRD-001 v0.9 → resolved in v1.0 |
| Review method | Structured walkthrough (BA presents section by section; reviewers comment) + 24 h written comment window |
| Simulated date | 30-Dec-2026, 11:00–13:00 |
| Attendees (fictional) | Arjun Rao (Sponsor), Karan Malhotra (PM), Neha Kapoor (CTO), Vikram Singh (Ops), Priya Nair (Finance), Meera Joshi (CS), Rahul Verma (QA), Senior BA review role |

## 1. Walkthrough Agenda
1. Purpose of review and what "approve" means (10 min)
2. Sections 1–8: context, scope, AS-IS / TO-BE (25 min)
3. Section 9: business requirements and acceptance criteria (30 min)
4. Sections 10–11: business rules and compliance (30 min)
5. Sections 12–17: assumptions, risks, dependencies, metrics, open decisions (15 min)
6. Comment triage and next steps (10 min)

## 2. Review Comment Register

**Resolution values:** Accepted (BRD changed) · Accepted – no change · Deferred (outside this baseline) · Rejected (with reason)

| RC ID | Reviewer | Section | Comment [SIMULATED] | Resolution | BA response / change made |
|---|---|---|---|---|---|
| RC-01 | Finance | §11, §16 | "Gig-worker social security contributions could hit our ₹10 margin. Where is that?" | **Accepted** | Added CR-08, risk R-19, and KPI-13 note; unit economics to be updated before Gate 4 |
| RC-02 | CTO | §10.3 | "'Nearest rider' is ambiguous: straight line or road? The cost differs." | **Accepted** | Added BRU-16: maps travel time, with straight-line fallback |
| RC-03 | CTO / QA | §9.3 BR-18 | "Median wait ≤ 8 min can't be tested in UAT – no real volume." | **Accepted** | Split: UAT criterion = dispatch starts at computed time ± 1 min; ≤ 8 min stays a pilot KPI |
| RC-04 | Ops | §8 | "Who does onboarding and the ops desk? The BRD assumes people we haven't hired." | **Accepted** | Added §8.4 TO-BE operating model and assumption A-16 |
| RC-05 | Ops | §10.2 | "I need a trigger to review restaurants that keep ignoring orders." | **Accepted** | Added BRU-11 (acceptance-rate review, configurable 80%) |
| RC-06 | Sponsor | §5 | "Add a referral programme – 'invite a friend, get ₹50'." | **Deferred** | New scope after Gate 2. Logged as change-request candidate **CRC-01** for Phase 7 change control. BR-10 promo code already gives an acquisition lever; referrals need fraud controls (self-referrals, fake accounts) |
| RC-07 | Sponsor | §5.2 | "Can we reconsider iOS for launch?" | **Rejected** (for the pilot) | D-02 stands: about 11% iPhone in the (synthetic) survey, App Store review risk in Week 11, extra QA. Cross-platform code keeps iOS cheap later. Sponsor accepted (simulated) |
| RC-08 | CS | §10.4 BRU-28 | "₹300 CS refund limit may be low for big family orders." | **Accepted – no change** | Kept ₹300 default (configurable); review after 2 pilot weeks using override data |
| RC-09 | CS | §10.4 | "How do we refund a COD customer? There's no wallet." | **Accepted** | Added BRU-29: COD refunds by UPI/bank transfer |
| RC-10 | Finance | §10.7 | "Restaurant payouts must wait until the 24 h complaint window closes." | **Accepted** | BRU-39: Mon–Sun cycle paid the following Wednesday |
| RC-11 | Finance (legal input) | §10.1 | "Don't force restaurants to match prices across platforms. Regulators have looked at this." | **Accepted** | Added BRU-06: no price-parity or exclusivity obligations (legal to confirm) |
| RC-12 | CTO | §9.1 BR-05 | "Recomputing ETA constantly will blow the maps budget." | **Accepted – no change** | Noted for SRS: ETA recomputed on status change and at a fixed interval during the trip; NFR-COST-01 applies |
| RC-13 | QA | §9.1 BR-02 | "'Find quickly' is subjective – how do I test it?" | **Accepted** | Criterion changed to a 5-user usability test: ≥ 90% of tasks in ≤ 3 interactions |
| RC-14 | Draft check (not an external reviewer) | §16 | "KPI-08 'proxy baseline 24%' is wrong: that's the share of people who *ever* had a cancellation, not a cancellation rate." | **Accepted** | §16 clarified: survey figure is not a rate; no valid baseline yet |

**Summary:** 14 comments · 10 Accepted (BRD changed) · 2 Accepted – no change · 1 Deferred · 1 Rejected

*(Accepted = RC-01, 02, 03, 04, 05, 09, 10, 11, 13, 14 · Accepted – no change = RC-08, RC-12 · Deferred = RC-06 · Rejected = RC-07)*

## 3. Change-Request Candidates Raised During Review
| ID | Request | Raised by | Status | Next step |
|---|---|---|---|---|
| CRC-01 | Referral programme | Sponsor | Deferred to change control | Impact analysis in Phase 7 if still wanted |

## 4. Written Sign-off Request (template sent to signatories)

> **Subject:** [Action required by 06-Jan-2027] FoodFlow BRD v1.0 – sign-off (FF-BRD-001)
>
> Hi Arjun, Vikram, Priya and Neha,
>
> Attached is the FoodFlow Business Requirements Document **v1.0**. It includes all 14 comments from the 30-Dec walkthrough (resolution log: FF-BRD-RVW-001).
>
> **What I'm asking for:** your decision (Approve / Approve with conditions / Reject) in §18 of the BRD by **Wednesday 06-Jan-2027, 18:00**.
>
> **What approval means:**
> 1. The BRD correctly describes the business need, scope, requirements, business rules and success measures for the pilot.
> 2. The working assumptions for open decisions D-01 – D-10 (§17) are accepted unless you note otherwise.
> 3. Changes after approval go through the change request process.
>
> **What approval does *not* mean:** it doesn't fix technical design or screen layouts. Those come in the SRS (Phase 4) and design (Phase 6), which you'll also review.
>
> **Please look closely at:**
> - Arjun: §5 scope, §17 decisions
> - Vikram: §8.4 operating model, §10.2–10.5 rules
> - Priya: §10.4–10.7 money rules, §11 compliance
> - Neha: §9 feasibility, §15 dependencies
>
> If you can't approve, please list the specific sections and changes needed. I'm happy to set up 20 minutes to resolve them.
>
> Thanks,
> Ayush (Business Analyst, FoodFlow)

## 5. Sign-off Tracking
| Signatory | Sent | Reminder | Decision | Conditions | Date |
|---|---|---|---|---|---|
| Arjun Rao (Sponsor) | 31-Dec-2026 (simulated) | 05-Jan-2027 | Not simulated (see note) | – | – |
| Vikram Singh (Ops) | 31-Dec-2026 (simulated) | 05-Jan-2027 | Not simulated (see note) | – | – |
| Priya Nair (Finance) | 31-Dec-2026 (simulated) | 05-Jan-2027 | Not simulated (see note) | – | – |
| Neha Kapoor (CTO) | 31-Dec-2026 (simulated) | 05-Jan-2027 | Not simulated (see note) | – | – |

*No signature will be fabricated, and no individual sign-off was simulated. In this case study, Gate 3 approval is given by the learner acting on the Sponsor's behalf.*
