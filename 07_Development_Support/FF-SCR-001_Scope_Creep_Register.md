# Scope Creep Register

| Document Control | |
|---|---|
| Document ID | FF-SCR-001 |
| Version | 1.0 – Submitted for Gate 7 |
| Owner | Ayush Dubey, Business Analyst |
| Approver | Arjun Rao, Sponsor / Product Owner (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: as at 05-Feb-2027) |
| Status | **Approved – Gate 7 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

> **[SIMULATED]** The incidents are fictional but typical of a first sprint.

**Change request vs scope creep:** a change request comes through the front door, with an analysis and a decision. **Scope creep comes through the side door**: an unrecorded "small" addition made directly by a developer or at a stakeholder's request. This register records each one, how it was detected, what it cost and how it was closed. Creep isn't always bad intent, but it always uses capacity nobody approved.

| ID | What crept in | Entry point | Detected | Effort used | Action taken | Status |
|---|---|---|---|---|---|---|
| SC-01 | "Favourite restaurant" heart icon on Home | Developer initiative ("it only took an hour") | Sprint 1 review demo, 29-Jan | ≈ 1 pt, untested | Hidden behind a feature flag (off); idea added to the Phase 2 list; DoR reminder at the retrospective | Closed |
| SC-02 | Rider leaderboard on the admin panel | Ops lead messaged the web developer directly | Stand-up, 27-Jan ("I'm adding a small leaderboard for Vikram") | None (stopped in time) | Redirected to PO/BA. Declined for the pilot: leaderboards create incentive and fairness issues for gig workers and aren't in scope | Closed |
| SC-03 | Dark mode | Sponsor asked the designer during hi-fi | Hi-fi review, 22-Jan | 2 h design | Deferred to Phase 2. Designer and Sponsor agreed that requests go through the PO backlog | Closed |
| SC-04 | GST summary report "while you're building invoices" | Finance during refinement of US-058 | Refinement, 25-Jan | None | Split out as change request **CHG-08** (R1.1) | Converted to CHG |
| SC-05 | Multi-level menu categories (sub-categories) | Developer read "categories" broadly | Developer question DQ-08, 22-Jan | ≈ 3 pts – part of US-025's re-estimate | Trimmed to one level. Lesson: ask before building beyond the AC | Closed |
| SC-06 | Customer phone number shown to restaurants "for urgent calls" | Pilot restaurant asked Ops | Ops escalation, 28-Jan | None | Refused – breaks BRU-40 and the privacy notice. Masked calling (US-063) is in R1.1; until then calls are relayed by Support | Closed |

## Summary and Prevention
| Measure | Value |
|---|---|
| Incidents | 6 (2 by developers, 4 by stakeholders) |
| Capacity used without approval | ≈ 4 pts + 2 h design (≈ 7 % of Sprint 1 commitment) |
| Converted to formal change requests | 1 (SC-04 → CHG-08) |

**Prevention actions (agreed at the Sprint 1 retrospective, simulated):**
1. All requests go to the PO/BA, never directly to a developer. The team says "please raise it with Ayush" without discussing it.
2. The sprint review demo follows the AC list, so anything unplanned is visible.
3. "Not in the AC" is a reason to ask, not a licence to build (DoR R2).
4. Feature flags are allowed for experiments only with PO approval.
