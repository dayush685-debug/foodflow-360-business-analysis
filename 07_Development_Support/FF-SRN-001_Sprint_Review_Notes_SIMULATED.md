# Sprint Review Notes – Sprints 0 and 1 (and Decision Paper D-15)

| Document Control | |
|---|---|
| Document ID | FF-SRN-001 |
| Version | 1.0 – Submitted for Gate 7 |
| Owner | Ayush Dubey, Business Analyst |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: S0 review 15-Jan-2027; S1 review 29-Jan-2027; D-15 paper 01-Feb-2027) |
| Status | **Approved – Gate 7 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

> **[SIMULATED]** **No software exists.** These reviews did not take place. Demos, acceptance decisions, velocity and feedback are a realistic simulation for the case study. The forecast arithmetic and the D-15 options are real analysis on the simulated numbers.

## 1. Sprint 0 Review – 15-Jan-2027
| Item | Notes |
|---|---|
| Delivered | 14 of 15 pts planned capacity: US-061 SMS (sandbox), US-062 push, US-064 maps, US-056 event logging, US-048 admin roles |
| Environments | Dev and test environments, CI pipeline, gateway sandbox, maps keys |
| Issues | DLT template submitted without the Android app hash (found later as DQ-10) |
| PO decision | Accepted all 5 stories |

## 2. Sprint 1 Review – 29-Jan-2027
**Attendees (fictional):**
- Arjun Rao (Sponsor/PO), Neha Kapoor (CTO), Vikram Singh (Ops), Priya Nair (Finance), Sana Sheikh (UX), Rahul Verma (QA)
- Development team
- Rajesh (pilot restaurant owner, invited for the restaurant demo)
- BA facilitating

**Sprint goal:** customer can log in, find, cart and see the bill; restaurant can receive, accept and prepare. **Met, apart from the COD path (US-013 carried over).**

### 2.1 Demo and Acceptance (script built from the ACs)
| Story | Pts | Demo (AC walked) | PO decision |
|---|---|---|---|
| US-001 OTP login | 5 | AC-001-01..05 (lockout shown with a test number) | Accepted |
| US-002 Location / address | 5 | AC-002-01..04, including out-of-zone | Accepted |
| US-004 Consent and grievance | 2 | AC-004-01/02 | Accepted – Legal wording still placeholder (CR-01) |
| US-005 Restaurant list | 5 | AC-005-01..03; "Closes soon" (BRU-48, from DQ-07) | Accepted |
| US-006 Search | 3 | Prefix/contains match (D-13 simplification) | Accepted |
| US-007 Filters | 3 | Veg, cuisine, rating, time | Accepted |
| US-008 Menu | 5 | Veg markers, FSSAI number, out-of-stock | Accepted |
| US-009 Cart | 3 | Replace-cart dialog | Accepted |
| US-010 Bill | 3 | Worked example ₹386.50 → ₹387 (RCD-02) | Accepted |
| US-024 Restaurant login and staff | 3 | Staff cannot see the menu editor | Accepted |
| US-026 Stock toggle | 2 | Change appears on the customer menu in < 10 s | Accepted |
| US-028 Store status | 2 | Pause with auto-resume; accepted orders unaffected (AC-028-03) | Accepted |
| US-029 New-order alert | 5 | Banner + sound on two tablets (DQ-04) | Accepted – Rajesh: "I can hear it from the tandoor." |
| US-030 Accept / reject | 5 | 180 s auto-cancel shown with a shortened test timer | Accepted |
| US-031 Ready / extend | 3 | Extend once; ETA recalculation stubbed until dispatch (S2) | Accepted with note: ETA link re-tested in S2 |
| **US-025 Menu management** | 5 | Partially demoed | **Not done** – re-estimated to 8 (photos, add-ons; SC-05 work removed) |
| **US-013 COD** | 3 | Not demoed | **Not done** – blocked 4 days by DQ-02 |

### 2.2 Metrics
| Measure | Value |
|---|---|
| Committed | 62 pts (17 stories) |
| Done | **54 pts (15 stories) = 87 %** |
| Velocity trigger (D-13) | Absolute 46 ✔ · 85 % of commitment (53) ✔ → **not fired** |
| Scope creep found | SC-01 (favourites icon) during the demo; SC-05 linked to US-025 |
| Defects open at review | 3 Medium, 0 High (simulated) |

### 2.3 Feedback Captured
| # | From | Feedback | Routed to |
|---|---|---|---|
| 1 | Sponsor | "Can customers schedule orders for later?" | CHG-04 → rejected for R1.0/R1.1 (FF-CHG-001) |
| 2 | Pilot restaurant | Wants payouts twice a week | CHG-05 (configuration) |
| 3 | Ops | Wants the 120 s "not acknowledged" alert to show the restaurant's phone number for a quick call | Accepted as an S2 detail of US-051 (admin sees restaurant contacts – no scope change) |
| 4 | QA | Shortened timers are needed in test for all rule timers | Accepted – test configuration profile (CTO) |
| 5 | Finance | GST rates still not confirmed (TBD-01) | **Escalated** – the bill is built on the configurable rate table, but invoices can't be approved without rates. Due before S3 |

## 3. Decision Paper D-15 – Remaining Must Scope vs Forecast (01-Feb-2027)
**Prepared by:** BA with the CTO. **Decision-maker:** Sponsor. **Needed by:** 05-Feb-2027 (the date set in D-13).

### 3.1 The Problem
The trigger passed, but the arithmetic does not:

| | Points |
|---|---|
| Must remaining after S1 (191 − 14 − 54, + 3 US-025 re-estimate) | **126** |
| Forecast capacity at S1 rate 87 % (S2: 92 → 80; S3: 15 → 13) | **93** |
| **Gap** | **33 pts** |

*Why the trigger missed it:* D-13 left a known gap of about 7 points even at 100 % velocity. At 87 % that gap becomes 33. The trigger tested velocity and assumed that passing it meant the scope fits. **Lesson recorded for Phase 12:** a trigger should test the **forecast gap**, not velocity alone.

### 3.2 Options
| Option | Effect on gap | Cost | Other impact |
|---|---|---|---|
| **A. Further simplification** (CHG-07: 10 stories, list in FF-PB-001 / FF-SB-001) | −16 → gap 17 | ₹0 | More manual work for Ops/Finance in the pilot; AC-016-01 tracking refresh 15 s → 30 s; menu structure set up by Ops |
| **B. Extend both contract developers through S3** (5 days each) | −10 (12 × 87 %) → combined with A, gap ≈ 7 | ≈ ₹0.66 L from contingency (₹2.18 L → ₹1.52 L) | Lower contingency for UAT/launch issues (R-20) |
| **C. One-week launch slip** (go-live 05-Mar-2027) | −36 | ≈ ₹3.2 L people cost – **more than the remaining contingency**; needs extra budget | Breaks the investor date (C-01); marketing rebooked |
| **D. Cut Must stories** | Any | – | Pilot cannot run safely, legally or measurably – **not recommended** |

### 3.3 BA Recommendation [RECOMMENDATION]
**A + B now, with a guardrail for C:**
1. Approve the 10 simplifications (CHG-07) and the AC changes they need.
2. Extend the two contract developers through Sprint 3 (≈ ₹0.66 L).
3. **Guardrail:** at the Sprint 2 review (12-Feb), if Sprint 2 delivers fewer than 75 points, the Sponsor decides that day on option C. This time the guardrail is based on the forecast gap, not velocity alone.
4. The remaining gap of about 5–7 points is accepted as an explicit risk (R-20 stays High). Should items stay in R1.1.

**Why not C now:** it costs more than the remaining contingency and breaks a fixed external date. A and B together close most of the gap at about one-fifth of C's cost, and C remains available as a fallback with a clear trigger.

*Decision status: **Accepted (A + B + guardrail) at Gate 7, 15-Dec-2026** – learner on the Sponsor's behalf (simulated).*
