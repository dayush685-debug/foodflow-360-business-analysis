# Requirement Sign-Off – Phase 2 (Requirements & BRD Scope)

| Document Control | |
|---|---|
| Document ID | FF-RSO-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: signatory labels (QI-15). Before that: v1.0 Baselined at Gate 2 |
| Owner | Ayush Dubey, Business Analyst |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created | 15-Dec-2026 (project calendar: 24-Dec-2026) |
| Status | **Approved – Gate 2 (15-Dec-2026)** – simulated approval |

> **What is being signed:** agreement that the requirements below are complete and correct enough to write the BRD (Phase 3). This is **not** a final freeze. After the BRD is signed (Gate 3), changes go through Change Control.
> **Simulation notice:** no real person has signed. Signature cells must stay empty or be marked SIMULATED.

## 1. Artefacts Submitted for Approval
| Doc ID | Title | Version |
|---|---|---|
| FF-IQ-001 | Interview Questionnaire & Protocol | 1.0 |
| FF-MOM-002–005 | Interview & workshop minutes (simulated) | 1.0 |
| FF-BRR-001 | Business Requirement Register – 31 BRs | 0.1 |
| FF-PRIO-001 | MoSCoW Prioritisation & cut list | 0.1 |
| FF-FRC-001 | Functional Requirements Collection – 80 FRs | 0.1 |
| FF-NFR-001 | Non-Functional Requirements – 33 NFRs | 0.1 |
| FF-COMP-001 | Competitor Analysis | 0.1 |
| FF-GAP-001 | Gap Analysis | 0.1 |
| FF-ACL-001 | Assumptions & Constraints Log | 0.1 |

## 2. Scope Delta vs Baselined Scope (FF-SCOPE-001 v1.0)
Discovery changed the scope. These changes **must be explicitly approved** here, not slipped in silently.

| # | Change | Type | Reason (source) | Effort | Priority |
|---|---|---|---|---|---|
| SD-01 | Rider app in Hindi | Addition | 4/6 riders (F-D6) | M | Should |
| SD-02 | Masked calling integration (FR-INT-05) | Addition (new integration) | F-R8, F-D9; privacy (NFR-PRIV-02) | M + per-minute cost | Should (D-10) |
| SD-03 | Packaging charge per item | Addition | F-R7 | S | Should |
| SD-04 | Extend prep time; in-order item unavailability | Addition | F-R6, F-R4 | S | Must / Should |
| SD-05 | Rider SOS button | Addition | F-D7 | S | Should |
| SD-06 | Restaurant self-onboarding downgraded; Ops-assisted onboarding is the Must path | Change | F-R12; MoSCoW effort | – | Should |
| SD-07 | Commission model configurable as % **or** flat fee | Change | D-07; FF-COMP-001 | S | Must |
| SD-08 | KPI dashboard downgraded; KPI event capture is Must | Change | MoSCoW effort check | – | Should |
| SD-09 | Rider wait compensation | Addition (deferred) | F-D1, D-09 | M | Could |

**Net effect:** about +6 effort points of Should/Could work, offset by moving 2 Must items to Should. Must-have effort is roughly unchanged; contingency is thinner (R-16).

## 3. Decisions Required at Gate 2
| ID | Decision | Recommendation |
|---|---|---|
| D-01 – D-06 | Carried from Gate 1 (working assumptions) | Confirm, or note changes |
| D-07 | Restaurant pricing model at launch | Build both; pilot with % commission plus a flat-fee option for design partners |
| D-08 | Rider payout frequency | Twice weekly |
| D-09 | Rider wait compensation | Measure first; decide after 4 pilot weeks |
| D-10 | Masked calling | Include as Should; fallback = support-relayed calls |
| D-11 | Accept scope delta SD-01 to SD-09 | Accept |
| D-12 | Accept repositioning from "cheapest" to "most reliable & transparent" | Accept |

## 4. Known Limitations of this Requirement Set
1. Discovery evidence is simulated and small (3 restaurants, 6 riders, synthetic survey).
2. Effort sizing is indicative; it will be re-estimated from user stories in Phase 4.
3. Legal review of cancellation and refund wording is pending (AI-15).
4. Customer Support process requirements are light; to be expanded in Phase 5 exception flows.

## 5. Approval
| Role | Name | Decision | Date | Signature |
|---|---|---|---|---|
| Sponsor / Product Owner | Arjun Rao (fictional) – Gate 2 approval given by the learner on the Sponsor's behalf | Approved | 15-Dec-2026 | *[SIMULATED]* |
| Operations (delegated PO) | Vikram Singh (fictional) | Not recorded – only the Sponsor decision was simulated at this gate | – | *[SIMULATED]* |
| Finance & Compliance | Priya Nair (fictional) | Not recorded – only the Sponsor decision was simulated at this gate | – | *[SIMULATED]* |
| CTO | Neha Kapoor (fictional) | Not recorded – only the Sponsor decision was simulated at this gate | – | *[SIMULATED]* |
| Business Analyst | Ayush Dubey | Submitted | 15-Dec-2026 | – |
