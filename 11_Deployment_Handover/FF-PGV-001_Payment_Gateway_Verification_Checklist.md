# Payment Gateway Verification Checklist – Production

| Document Control | |
|---|---|
| Document ID | FF-PGV-001 |
| Version | 1.0 – Submitted for Gate 11 |
| Owner | Priya Nair, Finance & Compliance (fictional), with Ayush Dubey, BA |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: verified 25-Feb-2027) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Requirements | BR-04, IF-01, BRU-27, BRU-29, NFR-REL-01, NFR-REL-04, NFR-SEC-03, LRC-03 |

> ⚠ **[SIMULATED] – NO REAL PAYMENT WAS MADE.** The gateway, merchant account and transactions are fictional. The gateway is not named (FF-SCOPE-001 lists Razorpay, PayU or Cashfree as options), and no vendor-specific claim is made.

## 1. Why Payments Get Their Own Checklist
Payments are the one area where a defect **moves real money** on day one. They also depend on things the code does not control: KYC, the contract, settlement accounts and webhook URLs. Most launch-day payment failures are **configuration** failures. Examples are staging keys left in production, a webhook pointing at the wrong URL, or a payment method not enabled on the account.

## 2. Account and Contract
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| PG-01 | Merchant account **activated for live mode** after KYC (DEP-01, A-05) | Gateway dashboard: "Live" | Finance | Done |
| PG-02 | Settlement bank account = FoodFlow's current account; verified by the penny-drop test | Bank statement | Finance | Done |
| PG-03 | Settlement cycle and fees (MDR) per signed contract, entered in Finance's model | Contract; FF-OBJ-001 unit economics | Finance | Done – T+2 settlement **[ASSUMPTION per contract]** |
| PG-04 | Payment methods enabled: UPI, cards, net banking (BR-04); **no** wallets or EMI (not in scope) | Dashboard settings | Finance | Done |
| PG-05 | Business category and website/app details match the store listing | Dashboard profile | Finance | Done |

## 3. Technical Configuration
| ID | Check | Evidence | Owner | Status |
|---|---|---|---|---|
| PG-06 | Live API keys in the secret manager; staging keys **not** usable in production (key check on start-up) | Config check log | CTO | Done |
| PG-07 | Webhook URL = production endpoint; signature secret set; events subscribed: payment success, payment failure, refund processed, refund failed | Dashboard webhook page | CTO | Done |
| PG-08 | Webhook signature verified; forged webhook rejected (TC-PAY-007/008 repeated in production) | Production log | CTO, QA | Done |
| PG-09 | Duplicate webhook does not create a second order or charge (NFR-REL-01) | Replay test | QA | Done |
| PG-10 | Late success after the 15-min auto-fail is ignored and logged (DEF-002 regression) | Production log | QA | Done |
| PG-11 | "Payment pending" orders resolved by status query within 15 min (NFR-REL-04) | Scheduler log | CTO | Done |
| PG-12 | Hosted checkout / SDK only; no card data touches FoodFlow servers (NFR-SEC-03) | Architecture check | CTO | Done |

## 4. Live Transactions (LRC-03)
| ID | Test | Expected | Result [SIMULATED] | Status |
|---|---|---|---|---|
| PG-13 | ₹10 UPI payment (Priya's own UPI; internal test order) | Order confirmed; payment shows "captured" | Confirmed in 3 s | Done |
| PG-14 | ₹10 card payment (company card) | Confirmed | Confirmed | Done |
| PG-15 | Full refund of PG-13 through the admin panel | Refund created; customer sees "Refund initiated"; money back in the source account | Refund accepted by the gateway at once; bank credit to be confirmed by Priya on 26-Feb | Done (initiated) |
| PG-16 | Item-level refund of part of PG-14 | Partial refund API works | ₹5 refunded | Done |
| PG-17 | Settlement report for 25-Feb downloadable; matches FoodFlow's records | Report = 2 payments, 2 refunds | Report for 25-Feb available only next morning | **Open – non-blocking** (26-Feb 09:00, before go-live at 11:00) |

## 5. Finance Operations
| ID | Check | Owner | Status |
|---|---|---|---|
| PG-18 | Daily reconciliation: gateway settlement report vs FoodFlow payments vs bank credit (procedure in FF-BUM-001 §6) | Finance | Done |
| PG-19 | Chargeback and dispute process: who responds, evidence pack (order log, OTP delivery proof), deadline | Finance + Support | Done |
| PG-20 | Refund-failure path: failed refunds reach the Finance queue; bank/UPI transfer within 3 working days (BRU-47) | Finance | Done |
| PG-21 | Gateway outage plan: show "Online payment unavailable – pay cash" **only if** the customer is COD-eligible; otherwise "try again later". No manual card collection | Ops + Finance | Done |
| PG-22 | Gateway account manager and escalation contacts in the escalation sheet | Finance | Done |

## 6. Summary
21 of 22 checks done; PG-17 (first settlement report) is due 26-Feb 09:00, before go-live [SIMULATED]. **Residual risk:** the settlement period is assumed from the contract (PG-03), and the first real settlement will be on 28-Feb. Finance reconciles that first settlement line by line (hypercare item).
