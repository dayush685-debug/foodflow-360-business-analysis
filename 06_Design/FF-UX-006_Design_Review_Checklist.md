# Design Review Checklist

| Document Control | |
|---|---|
| Document ID | FF-UX-006 |
| Version | 1.0 – Submitted for Gate 6 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Sana Sheikh (UX), Rahul Verma (QA), Neha Kapoor (CTO) – fictional |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 6) |
| Status | **Approved – Gate 6 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

**What the results mean.** **[ACTUAL]** means the BA performed the check on the deliverables in this folder (a desk review, script or rendering check). **[SIMULATED]** means the result stands for a reviewer's judgement that did not really happen. **Not yet** means the check can only be done in a later stage (hi-fi design, build or usability testing). **No usability testing with real users has taken place.**

Result values: ✔ Pass · ◐ Pass with action · ✘ Fail · – Not yet

## A. Requirements Coverage and Traceability
| # | Check | Result | Evidence |
|---|---|---|---|
| A1 | Every user-facing story has at least one screen | ✔ [ACTUAL] | Script check: 59 of 66 stories mapped; the 7 unmapped are backend-only (FF-UX-001 §6) |
| A2 | Every screen traces to a story or rule | ✔ [ACTUAL] | FF-UX-001: no orphan screens |
| A3 | Every Must story with UI has a wireframe or an agreed template | ✔ [ACTUAL] | 31 screens wireframed; the remaining 29 mapped to templates M1–M4 / W1–W4 |
| A4 | Annotations cite valid AC / BRU / UI IDs | ✔ [ACTUAL] | Placeholder references found and corrected before submission (AC-001, AC-010) |
| A5 | Customer flow matches FF-PM-008 (S01–S14 order) | ✔ [ACTUAL] | Navigation sitemap FF-UX-002 §2 |
| A6 | Exception flows EX-01..08 have screen support | ✔ [ACTUAL] | S09x (EX-01), SX3 (EX-02), A02 alerts (EX-03), SX1/A03 (EX-04), SX2/A04 (EX-05), S11 banner (EX-06), D11 (EX-07), helpline (EX-08) |
| A7 | R1.1 / Phase 2 items are visibly marked and not designed as R1.0 | ✔ [ACTUAL] | Promo, masked call, typo search, SOS, earnings, ratings labelled |

## B. Business Rules and Money
| # | Check | Result | Evidence |
|---|---|---|---|
| B1 | Bill shows every line, rounding shown, no "other charges" | ✔ [ACTUAL] | CUS-S08 (UI-01, SRS §5.1) |
| B2 | Refund amount shown before every cancel/refund | ✔ [ACTUAL] | CUS-SX1, ADM-A03, ADM-A04 |
| B3 | Timers shown match configured rule values | ✔ [ACTUAL] | FF-UX-005 §3 vs FF-BRC-001 |
| B4 | Tax lines use final rates | – Not yet | Illustrative until TBD-01 (Finance, Week 6) |
| B5 | Maker-checker visible in payout approval | ✔ [ACTUAL] | ADM-A09 |
| B6 | Sample data internally consistent (order IDs, amounts, riders) | ✔ [ACTUAL] | One inconsistency found (A03 cause code vs timeline) and fixed |

## C. Usability Heuristics (Nielsen's 10, desk evaluation by BA)
| # | Heuristic | Result | Note |
|---|---|---|---|
| C1 | Visibility of system status | ✔ [ACTUAL] | Order timeline, ETA, alert bands, countdowns |
| C2 | Match with the real world | ✔ [ACTUAL] | ₹, clock-time ETA, "food not ready" language |
| C3 | User control and freedom | ✔ [ACTUAL] | Cancel within grace; back rules NAV-02/03 prevent harmful back-navigation |
| C4 | Consistency and standards | ✔ [ACTUAL] | 8 templates, shared components (FF-UX-004 §4) |
| C5 | Error prevention | ✔ [ACTUAL] | Disabled states with reasons, double-submit prevention (IX-02), replace-cart dialog |
| C6 | Recognition rather than recall | ✔ [ACTUAL] | Saved address, prep chips, cause-code lists |
| C7 | Flexibility and efficiency | ◐ [ACTUAL] | Reorder is R1.1 (US-023). Acceptable for pilot |
| C8 | Minimalist design | ◐ [ACTUAL] | Admin A03 is dense; hi-fi to group actions. Action UX-A1 |
| C9 | Help users recover from errors | ✔ [ACTUAL] | Error catalogue FF-UX-005 §5 |
| C10 | Help and documentation | ◐ [ACTUAL] | "How is my pay calculated?" (rider); restaurant onboarding guide not yet written. Action UX-A2 (Phase 11 training material) |

## D. Accessibility, Localisation, Device
| # | Check | Result | Note |
|---|---|---|---|
| D1 | Touch targets ≥ 48 dp; rider primary buttons full width | ✔ [ACTUAL] | Templates M2/M3 |
| D2 | Colour not the only signal (veg marker + label, alert icon + text) | ✔ [ACTUAL] | UI-06 |
| D3 | WCAG 2.1 AA contrast | – Not yet | Requires the hi-fi colour palette (NFR-ACC-01) |
| D4 | 130 % font scaling | – Not yet | Test on device in Sprint 2 |
| D5 | Hindi string length for the rider app | ◐ [ACTUAL] | Layout allows ~30 % longer strings; translation review by a native speaker pending (NFR-LOC-02, R1.1) |
| D6 | Smallest supported screen (320 dp) | – Not yet | Device test in QA (Phase 8/9) |
| D7 | Restaurant alert visible from 3 m | ◐ [SIMULATED] | UX judged the band size adequate. Real check at a pilot restaurant before go-live (Action UX-A3) |

## E. Privacy, Legal, Security
| # | Check | Result | Note |
|---|---|---|---|
| E1 | Customer phone never shown to restaurant or rider | ✔ [ACTUAL] | First name only (BRU-40) |
| E2 | Consent, privacy notice, grievance contact, account deletion | ✔ [ACTUAL] | CUS-S02, S16 (US-004). Wording by Legal (CR-01) |
| E3 | FSSAI licence number on restaurant page | ✔ [ACTUAL] | CUS-S05 |
| E4 | Exact drop address hidden in offer before acceptance | ✔ [ACTUAL] | RID-D04 |
| E5 | OTP not exposed on lock screen | – Not yet | QA device check (FF-UX-005 §6 note) |
| E6 | Admin pages role-filtered; no permission → hidden | ◐ [ACTUAL] | Permission matrix needs confirmation (FB-05) |

## F. Feasibility and Cost (CTO)
| # | Check | Result | Note |
|---|---|---|---|
| F1 | No screen needs a capability outside the approved architecture | ✔ [SIMULATED] | CTO review comment: navigation via Google Maps intent, not in-app turn-by-turn |
| F2 | Live tracking within the maps budget (≤ 15 calls per order) | ◐ [SIMULATED] | Map tile/SDK pricing to be confirmed in Sprint 1 (R-related: NFR-PERF-05) |
| F3 | Real-time board feasible (≤ 5 s p95) | ✔ [SIMULATED] | Push + live connection with 15 s polling fallback (IX-06) |
| F4 | Effort impact of Phase 6 changes | ✔ [SIMULATED] | FB items accepted ≈ 3 points, within Sprint 1–2 buffer |

## G. Summary
| Result | Count |
|---|---|
| ✔ Pass | 28 |
| ◐ Pass with action | 7 |
| ✘ Fail | 0 |
| – Not yet (later stage) | 5 |
| **Total checks** | **40** |

**Actions:**
- **UX-A1:** simplify the ADM-A03 action area in hi-fi.
- **UX-A2:** restaurant and rider quick guides, prepared with the Phase 11 training material.
- **UX-A3:** test alert visibility at one pilot restaurant before go-live.

"Not yet" items carry forward to the Phase 8 test strategy.
