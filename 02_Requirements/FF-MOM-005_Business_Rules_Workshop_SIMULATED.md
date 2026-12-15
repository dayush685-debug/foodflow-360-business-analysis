# Minutes – Business Rules Workshop: Cancellations, Refunds, COD & Payouts

> ## ⚠ SIMULATED MEETING
> Fictional attendees; role-played discussion. Rules below are **proposed drafts** to be finalised in the BRD (Phase 3) after legal and tax review.

| Document Control | |
|---|---|
| Document ID | FF-MOM-005 |
| Version | 1.0 |
| Facilitator / Minute-taker | Ayush Dubey (BA) |
| Simulated date | 23-Dec-2026, 11:00–12:30 |
| Attendees (fictional) | Vikram Singh (Ops), Priya Nair (Finance), Meera Joshi (CS Lead), Neha Kapoor (CTO, last 30 min), Ayush Dubey (BA) |
| Purpose | Close the gap from FF-MOM-001 Q5: "Who pays for cooked food when an order is cancelled?" |

## 1. Proposed Cancellation & Refund Matrix

| Rule ID | Order stage | Cancelled by / cause | Customer refund | Restaurant paid for food? | Cost borne by |
|---|---|---|---|---|---|
| BRU-01 | Placed, not yet accepted | Customer | 100% | No | – |
| BRU-02 | Placed, not accepted within 3 min (auto-cancel) | System (restaurant timeout) | 100% | No | Restaurant (counted in KPI-04) |
| BRU-03 | Accepted, within 60-sec grace period | Customer | 100% | No | – |
| BRU-04 | Accepted, after grace period | Customer | 0% by default; CS may override (see BRU-09) | Yes | Customer |
| BRU-05 | Any stage | Restaurant (item unavailable, closing, overload) | 100% | No | Restaurant (penalty after 3 per week – amount TBD) |
| BRU-06 | Food ready, no rider found within 15 min | Platform | 100% | **Yes** | FoodFlow |
| BRU-07 | Picked up, not delivered (accident, rider fault) | Platform / rider | 100% | Yes | FoodFlow (recovery from rider per policy – TBD) |
| BRU-08 | Online payment debited but order not created | Payment failure | 100%, auto-refund | No | – (gateway reversal) |
| BRU-09 | Customer complaint: missing / wrong item | CS investigation | Item-level partial refund, CS may approve up to ₹300 without escalation | Deducted if restaurant at fault | Restaurant or FoodFlow by cause |
| BRU-10 | COD order refused at door | Customer | n/a | Yes | FoodFlow; customer's COD disabled (D-03) |

**Discussion record [SIMULATED]:**
- Finance wanted BRU-04 strict (no refunds after acceptance). CS argued this would hurt ratings. **Compromise:** default 0%, with a CS override for genuine cases, logged with a reason code. Override rate is to be monitored.
- Ops raised that BRU-06 makes FoodFlow pay for food when riders are short. This is the right incentive: the platform should own the dispatch failure. It also makes **R-04 (rider supply) a direct financial risk.**

## 2. COD Rules (subject to D-03)
| Rule ID | Rule |
|---|---|
| BRU-11 | Riders may decline offers without penalty during the pilot |
| BRU-12 | COD available only for orders ≤ ₹800 (configurable) |
| BRU-13 | A customer's COD is disabled after 1 refused COD order (CS can re-enable) |
| BRU-14 | Rider cash-in-hand limit ₹2,000 (configurable); above it, rider gets no COD offers until cash is deposited |
| BRU-15 | Rider deposits cash daily via UPI to the FoodFlow collection account; Finance reconciles daily |

## 3. Refund Timelines
| Rule ID | Rule |
|---|---|
| BRU-16 | Refund initiated by system or CS within 2 hours of the decision (target); customer notified with expected credit time |
| BRU-17 | Credit timing depends on gateway and bank (commonly a few working days); the app shows status "Initiated → Processed by bank" |

## 4. Open Disagreements → Decisions for Sponsor
| ID | Topic | Positions | BA Recommendation |
|---|---|---|---|
| D-08 | Rider payout frequency | Riders: daily (F-D4). Finance: weekly (less effort, fewer bank charges). | **Twice weekly** in pilot (manual bank file, Mon/Thu); daily on-demand payout considered for product Phase 2 once volume is known |
| D-09 | Rider wait compensation | Ops: pay ₹1/min after 10 min wait past ready time, cap ₹15. Finance: not until economics are proven. | **Measure first:** capture wait time from day 1 (needed for KPI-06 anyway); decide compensation after 4 weeks of data. Build as "Could". |
| D-07 | Restaurant pricing model | Finance: % commission (scales with order value). Ops: flat per-order fee is easier to sell against zero-commission competitors. | System must support **both** (config); launch model chosen by Sponsor after competitor review (FF-COMP-001) |

## 5. Action Items
| # | Action | Owner | Due |
|---|---|---|---|
| AI-15 | Legal review of cancellation and refund policy wording (consumer protection) | Finance + Legal | 08-Jan-2027 |
| AI-16 | Define restaurant penalty amount for BRU-05 | Ops + Finance | 31-Dec-2026 |
| AI-17 | Add all BRU rules to Business Rules section of BRD | BA | Phase 3 |
