# Gap Analysis

| Document Control | |
|---|---|
| Document ID | FF-GAP-001 |
| Version | 1.0 – Baselined at Gate 2 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Senior BA review role (simulated) |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 2 (15-Dec-2026)** – simulated approval |

Gap analysis compares **where things are (current state)** with **where they need to be (desired state)**. The difference becomes requirements, process changes or business actions. Not every gap is closed by software.

Current-state evidence comes from simulated discovery (FF-MOM-002 to 005), so all gaps are provisional.

## Part A – Stakeholder Experience Gaps

| Gap ID | Area | Current State [SIMULATED evidence] | Desired State | Gap | How FoodFlow closes it | Type | BR |
|---|---|---|---|---|---|---|---|
| G-01 | Rider waiting | Median 11 min wait at pickup (MoM-003, synthetic) | ≤ 8 min (KPI-06) | ~3 min per pickup | Prep-time-aware dispatch; food-ready signal; prep-time extension | System + process | BR-13, BR-18 |
| G-02 | Missed restaurant orders | Alerts missed in noisy kitchens; multiple tablets (MoM-002 F-R5) | Median acceptance ≤ 2 min (KPI-03) | No reliable attention mechanism | Repeating alert until acknowledged; auto-cancel at 3 min with refund | System | BR-12 |
| G-03 | Stale availability | Out-of-stock not updated during rush (F-R4) | Menu reflects stock in real time | Manual, multi-app updates | One-tap toggle; in-order item unavailability flow | System | BR-11 |
| G-04 | Fee surprises | 52% surprised by final bill (MoM-004, synthetic); incumbents' fees rising [SOURCED] | Full price known before payment | Fees revealed late / feel opaque | Itemised bill before payment; low, fixed platform fee | System + pricing policy | BR-03 |
| G-05 | Delay communication | Customers learn about delays after food is late (C2) | Proactive notice when ETA slips | No early warning | ETA recalculation + notification at > 10 min slip | System | BR-05 |
| G-06 | Refund visibility | Refunds slow and silent (C4) | Customer sees status at each stage | No status tracking | Refund status view; initiate ≤ 2 h (BRU-16) | System + SLA | BR-07 |
| G-07 | Rider earnings visibility | Riders decline orders when distance or pay unknown (F-D2) | Informed accept/decline | Missing info at offer time | Show both distances + earnings on offer | System | BR-17 |
| G-08 | Rider payout timing | Riders want daily; weekly is a deterrent (F-D4) | Payout frequency acceptable to riders and Finance | Policy gap | Twice-weekly payouts (D-08) | **Policy (not software)** | BR-26 |
| G-09 | Cancellation cost ownership | Undecided (MoM-001 Q5) | Clear rules by stage and cause | No policy | Cancellation & refund matrix BRU-01–10 | **Policy** + system | BR-06 |
| G-10 | Rider safety | Insurance and safety concerns (F-D7) | Riders feel protected | No insurance arrangement | Group insurance (business action); SOS button | **Business** + system | FR-RID-12 |
| G-11 | Restaurant onboarding | Owners won't fill forms (F-R12) | 25–40 live restaurants by launch | Self-serve isn't enough | Ops-assisted onboarding via admin | **Process** + system | BR-16 |
| G-12 | Rider language | 4/6 riders prefer Hindi | Riders understand every screen | English-only plan | Hindi rider app | System | BR-21 |

## Part B – Competitive Gaps (FoodFlow vs incumbents)

| Gap ID | FoodFlow is behind on | Severity | Response | Accept / Close |
|---|---|---|---|---|
| CG-01 | Catalogue size (25–40 vs very large) | **High** – customers' top adoption driver (70%, synthetic) | Concentrate supply in one dense zone; prioritise restaurants customers name in survey | Partly close (Ops) |
| CG-02 | Discounts and membership | Medium | Don't compete on discounts; compete on reliability and transparent pricing | **Accept** |
| CG-03 | iOS and web availability | Low (≈11% iPhone, synthetic) | Android-first; iOS from cross-platform code later | Accept for pilot |
| CG-04 | Mature restaurant analytics and ads | Low for small restaurants | Simple tools that save time at peak | Accept |
| CG-05 | Fleet size and batching | Medium | Prep-time-aware timing in a dense zone | Partly close |
| CG-06 | Restaurant pricing vs zero-commission entrant | Medium (only if entrant arrives – R-17) | Configurable pricing; reliability positioning | Monitor |

## Part C – Gaps Requiring Action Outside the Project
| Gap | Owner | Why the BA still records it |
|---|---|---|
| G-08 Payout policy | Finance | Drives payout statement requirements |
| G-10 Rider insurance | Ops | Affects rider adoption (R-04) |
| G-11 Field onboarding team | Ops | Launch readiness criterion LRC-01 |
| CG-01 Restaurant supply | Ops / Sponsor | Biggest adoption risk (R-03); the software can't fix it |

**BA takeaway:** 4 of the 12 experience gaps are mainly **policy or operations** gaps. A BA who turns every gap into a feature over-builds and still fails.
