# Process Validation Walkthrough and Gap Log

| Document Control | |
|---|---|
| Document ID | FF-PM-009 |
| Version | 1.0 – Submitted for Gate 5 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Vikram Singh (Ops), Meera Joshi (CS), Priya Nair (Finance), Neha Kapoor (CTO) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 5) |
| Status | **Approved – Gate 5 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

> **[SIMULATED]** No real walkthrough took place. The participants are fictional and the comments below are **synthetic**. They were written by the BA to show the kind of questions a real Ops, CS or Finance team would raise. The gaps themselves are **[ACTUAL]** findings from modelling. They emerged while drawing FF-PM-002 to 008, and the baseline documents were updated to address them (see §3).

## 1. Walkthrough Approach
| Item | Detail |
|---|---|
| Format | 90-minute "walk the wall" session. Each flow was projected and the owner narrated it step by step: "What happens next? Who does it? What if it fails?" |
| Participants (fictional) | Ops lead, CS lead, Finance lead, CTO, QA lead, BA (facilitator) |
| Flows walked | Order lifecycle (PM-002), exception flows EX-01 to EX-08 (PM-006), P2 and P4 (PM-007), screen flow (PM-008) |
| Validation questions | Is every trigger defined? Does every decision have all outcomes? Is every wait timed? Is every hand-off notified? Is every cost owned? Is every outcome measured? |

## 2. Gap Log
| ID | Found in | Gap | Severity | Resolution | Type | Release |
|---|---|---|---|---|---|---|
| G-PM-01 | PM-002, PM-008 | A customer realises the address is wrong **after** paying. No rule or path exists | Medium | **BRU-46**: the customer cannot edit the address after payment. Before pickup, the customer may cancel under BRU-20/22/23 or contact support. **CRC-02**: Ops edits the address before pickup if the new location is within the zone and ≤ 1 km from the original | Rule (clarification) + CR candidate | Rule R1.0; CRC-02 R1.1 (Should) |
| G-PM-02 | PM-003 BP-01, AD-02 | Does closing the store also cancel orders that are already accepted? | Medium | No. Closing or pausing affects only **new** orders. Accepted orders must be completed. **AC-028-03** added | AC clarification | R1.0 |
| G-PM-03 | PM-001 rider journey, AD-03 | A rider who arrives before the food is ready has no information and phones the restaurant | Low | The rider app shows "Food not ready – expected in X min" from the restaurant's FRT. **AC-039-04** added | AC clarification | R1.0 |
| G-PM-04 | PM-006 EX-05, PM-007 P2 | Gateway refund API fails repeatedly. The customer is left with no money and no order | High | **BRU-47**: automatic retry. After 3 failures within 24 h, the refund moves to the Finance queue and is paid by bank or UPI transfer within 3 working days. The customer is notified. **AC-054-05, AC-057-03** added | Rule + AC | R1.0 |
| G-PM-05 | PM-007 P4 | Who approves payout files? Not stated anywhere | Low | Maker-checker added to FF-BRC-001 §3: prepared by one Finance user, approved by another before export | Governance clarification | R1.0 |
| G-PM-06 | PM-004 AD-05 | A customer cancels within the grace period after acceptance. The restaurant may already be cooking and is told only by a silent status change | Medium | The restaurant gets a repeating alert until acknowledged. Row added to **SRS §5.5**. **AC-019-06** added | Notification clarification | R1.0 |
| G-PM-07 | PM-006 EX-06 | Should customers get automatic compensation for late delivery (as competitors sometimes give)? | Low | No compensation in MVP (no wallet; margin). Revisit with pilot data. Logged for the Phase 2 backlog | Decision recorded | Phase 2 |

**Scope impact.** G-PM-01 (rule only), 02, 03, 04, 05 and 06 are **clarifications of approved scope**: they add no new story. Estimated effort is about 3 story points, absorbed in S1 or S2 contingency; the CTO's simulated estimate is recorded. CRC-02 is new scope and goes through change control in Phase 7.

## 3. Baseline Documents Updated
| Document | Change | New version |
|---|---|---|
| FF-BRC-001 | BRU-46, BRU-47 added; §3 payout maker-checker | 1.1 |
| FF-SRS-001 | §5.5 row "Customer cancels after acceptance" | 1.1 |
| FF-AC-001 | AC-019-06, AC-028-03, AC-039-04, AC-054-05, AC-057-03 added (121 → 126) | 1.2 |
| FF-TRACKER-001 | CRC-02 added | 0.5 |

## 4. Synthetic Comments (illustrative)
| # | Participant (fictional) | Comment | BA response |
|---|---|---|---|
| 1 | Ops lead | "When the cancel prompt comes after 15 min ready, who calls the customer?" | Ops is prompted. The customer gets an automatic push and SMS with refund info (EX-03). A call is optional |
| 2 | CS lead | "Can we see the refund amount the customer saw before cancelling?" | Yes. Each cancellation logs the rule ID and amount shown (AC-019-05) |
| 3 | Finance lead | "Restaurant-caused refunds must reach the payout statement." | Already in AC-057-01 (attributable refunds deducted) |
| 4 | CTO | "The 2-minute ETA recalculation interval drives maps cost." | Within the NFR-PERF-05 budget of ≤ 15 calls per order. Monitor in UAT |
| 5 | QA lead | "Every timer needs boundary tests." | Test hooks are listed per exception in PM-006. They become the Phase 8 test design input |

## 5. Sign-off
Gate 5 approval is given by the learner on behalf of the fictional Sponsor. **No real signatures exist.**
