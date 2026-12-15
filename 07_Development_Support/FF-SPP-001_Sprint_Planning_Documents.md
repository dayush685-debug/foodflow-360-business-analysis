# Sprint Planning Documents – Sprints 1 and 2

| Document Control | |
|---|---|
| Document ID | FF-SPP-001 |
| Version | 1.0 – Submitted for Gate 7 |
| Owner | Ayush Dubey, Business Analyst (planning facilitated with Neha Kapoor, CTO, acting Scrum Master – fictional) |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: S1 planning 18-Jan-2027; S2 planning 01-Feb-2027) |
| Status | **Approved – Gate 7 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

> **[SIMULATED]** The planning meetings, team members and outcomes are fictional. No software has been developed. Capacity figures follow the method approved in FF-RPM-001 §3.

## 1. Shared Working Agreements

### 1.1 Definition of Ready (DoR): a story may enter a sprint only if
| # | Criterion |
|---|---|
| R1 | The story is in INVEST form, traced to an FR and a BR (RTM) |
| R2 | Acceptance criteria are approved (FF-AC-001); rule IDs are cited |
| R3 | Screens are wireframed or mapped to an approved template (FF-UX-001) |
| R4 | Dependencies (integrations, other stories) are available or stubbed |
| R5 | The team has estimated it, and it is ≤ 8 points (larger stories are split) |
| R6 | Open questions are logged in FF-DCL-001 with an owner and due date (it doesn't have to be fully answered) |

### 1.2 Definition of Done (DoD): a story is done only if
| # | Criterion |
|---|---|
| D1 | All acceptance criteria pass in the test environment (QA confirmed) |
| D2 | Code reviewed; unit tests for every rule and computation (RCD worked examples) |
| D3 | Configurable rule values are read from configuration, not hard-coded |
| D4 | Events are logged for KPIs (US-056), and admin actions are audit-logged (US-059) |
| D5 | No open Critical or High defects on the story |
| D6 | Product Owner accepted it in the sprint review |
| D7 | RTM updated (sprint, status) |

### 1.3 Ceremonies and the BA's Role
| Ceremony | When | BA's role |
|---|---|---|
| Backlog refinement | Weds, 1 h | Brings the next sprint's stories to Ready; answers questions; splits stories |
| Sprint planning | Day 1, 2 h | Explains each story's goal and ACs; confirms scope against capacity |
| Daily stand-up | Daily, 15 min | Listens for blockers that are requirement questions; logs them in FF-DCL-001 |
| Sprint review | Last day, 1 h | Prepares the demo script from the ACs; records PO acceptance and feedback |
| Retrospective | Last day, 45 min | Raises process issues (e.g. scope creep entry points) |
| Change control board | Fridays, 30 min | Presents impact analysis of change requests (FF-CHG-001) |

## 2. Team and Capacity
| Role | People (fictional) | S1 | S2 |
|---|---|---|---|
| Backend | Karan, Divya | 9 days each | 10 days each |
| Mobile | Aditi (customer), Rohit (rider) | 9 days each | 10 days each |
| Web | Sameer (restaurant + admin) | 9 days | 10 days |
| Contract backend (D-13) | Farhan | Onboarding (≈ 40 % productive) | Full |
| Contract mobile (D-13) | Nisha | Onboarding (≈ 40 % productive) | Full |

| Sprint | Core plan (FF-RPM-001) | Contract devs | **Plan** | Committed |
|---|---|---|---|---|
| S1 (18–29 Jan, 9 days) | 54 | +8 (onboarding) | 62 | **62** |
| S2 (01–12 Feb, 10 days) | 60 | +32 | 92 | **82** (see §4) |

## 3. Sprint 1 Planning – 18-Jan-2027
**Sprint goal:** *"A customer can log in, find an open restaurant, build a cart and see the full bill, and a restaurant can receive, accept and prepare an order on the dashboard. Online payment comes in Sprint 2; COD is the end-to-end path."*

| Item | Content |
|---|---|
| Commitment | 17 stories, 62 points (FF-SB-001 §S1): EP-01, EP-02, EP-03, EP-08, EP-09 core, US-013 COD |
| Why this scope | Customer and restaurant happy path first, so the riskiest integration (payments) builds on a working order flow (FF-RPM-001 §2) |
| Dependencies | Maps API keys (done in S0); DLT template approval for OTP SMS (**pending**, raised in S0) – dev uses the SMS sandbox |
| Known risks | Contract developers onboarding; 26-Jan holiday; COD cap rule ambiguity (later DQ-02) |
| DoR exceptions | US-025 menu: photo size limit not specified → logged as DQ-09, answered day 2 |

**Clarifying the velocity trigger (agreed at planning):** the D-13 trigger "Sprint 1 < 46 points" was calculated on the 54-point **core** plan, before contract developers were added. Planning agreed to check **both**: the absolute 46, and 85 % of the actual commitment (0.85 × 62 = 53 points). *BA note: this ambiguity should have been caught at Gate 4. Triggers need a stated basis.*

## 4. Sprint 2 Planning – 01-Feb-2027
**Sprint 1 outcome (simulated):** 54 of 62 points done (87 %). Both trigger checks pass (54 ≥ 46 and ≥ 53). Carried over: US-025 (re-estimated 5 → 8) and US-013 (blocked by DQ-02). See FF-SRN-001.

**Forecast that triggered escalation D-15:**
| | Points |
|---|---|
| Must remaining after S1 (incl. US-025 re-estimate +3) | 191 − 14 − 54 + 3 = **126** |
| Capacity forecast at S1 rate (87 %): S2 92 → 80; S3 15 → 13 | **93** |
| **Gap** | **33 pts (26 % of remaining scope)** |

The trigger passed, but the gap is real. Passing the trigger only showed velocity was acceptable; it didn't show the remaining scope fits. The BA and CTO therefore prepared decision D-15 (FF-SRN-001 §3) instead of waiting for the Sprint 2 review.

**Sprint goal:** *"An order can be paid online, dispatched to the nearest rider at the right time, tracked live and delivered with OTP; Ops can monitor, reassign and refund."*

| Item | Content |
|---|---|
| Commitment | 23 stories, **82 points**, planned with the D-15 simplified estimates (CTO and PO agreed to plan on them, subject to the Sponsor's decision by 05-Feb). The two carried stories were about half done |
| If D-15 is rejected | Re-plan on 05-Feb: US-051, US-052 and US-055 move to S3, and the launch-slip option comes back to the Sponsor |
| Dependencies | Gateway live keys (needs signed agreement – DEP); DLT templates approved 28-Jan (closed) |
| Highest-risk stories | US-045/046 dispatch (RCD-01), US-012 payment webhooks, US-054 refunds (RCD-02) |
| QA focus | Timers at boundaries, webhook replay, race conditions (RCD-03) |

## 5. Sprint 3 (forecast)
28 points forecast against ≈ 23 points of capacity (13 from the core team + about 10 if the contract extension in D-15 is approved). The remaining gap of about 5 points is covered by the D-15 guardrail: if Sprint 2 delivers fewer than 75 points, the Sponsor decides on 12-Feb whether to slip the launch by one week.
