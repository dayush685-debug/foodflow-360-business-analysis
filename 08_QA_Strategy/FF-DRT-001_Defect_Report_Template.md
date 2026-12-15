# Defect / Bug Report Template

| Document Control | |
|---|---|
| Document ID | FF-DRT-001 |
| Version | 1.0 – Approved at Gate 8 |
| Owner | Rahul Verma, QA Lead (fictional) – with Ayush Dubey, BA |
| Created / Revised | 15-Dec-2026 (project calendar: Week 9) |
| Status | **Approved – Gate 8** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Used in | Phase 9 Defect Register, Phase 10 UAT Defect Log. Tool fields in Jira mirror this template **[ASSUMPTION]** |

## 1. Template
| # | Field | Mandatory | Who fills it | Guidance |
|---|---|---|---|---|
| 1 | **Defect ID** | Y | Tool | `DEF-###` (UAT defects: `UAT-DEF-###`) |
| 2 | **Title** | Y | Reporter | *[Area] What is wrong + when.* ≤ 80 characters. ✗ "Payment bug" ✓ "[Payments] Order not created when success webhook arrives late" |
| 3 | Reported by / date | Y | Tool | |
| 4 | Environment and build | Y | Reporter | QA / UAT · RC number · timer profile (Fast / Real) |
| 5 | Device / OS / app version | Y for app defects | Reporter | e.g. Redmi 9A, Android 10, customer app 1.0.0-rc1 |
| 6 | **Linked test case** | Y (if found by a test) | Reporter | TC-ID from FF-TC-001 |
| 7 | **Linked requirement** | Y | Reporter, checked by BA | US / AC / BRU / NFR ID – from the test case's Requirement ID |
| 8 | Preconditions and test data | Y | Reporter | Account, restaurant, cart, order ID used |
| 9 | **Steps to reproduce** | Y | Reporter | Numbered, one action per step, starting from a known state |
| 10 | **Expected result** | Y | Reporter | Quote the acceptance criterion or rule – not an opinion |
| 11 | **Actual result** | Y | Reporter | What happened, with exact numbers and messages |
| 12 | Reproducibility | Y | Reporter | Always · Intermittent (x of y tries) · Once |
| 13 | Evidence | Y | Reporter | Screenshot / screen recording / log excerpt / API request-response, with order ID and timestamps |
| 14 | **Severity** | Y | Reporter (QA) | S1–S4, see §2 |
| 15 | **Priority** | Y after triage | PO / BA at triage | P1–P4, see FF-DPM-001 |
| 16 | Business impact | Y for S1–S2 | BA | Who is affected, how many orders, money at risk, workaround |
| 17 | **Classification** | Y after triage | BA | Defect · Requirement gap · Change request · Not a defect · Duplicate · Environment/data issue (see §4) |
| 18 | Workaround | N | Reporter / BA | |
| 19 | Status | Y | Tool | New → Triaged → Open → Fixed → Ready for Retest → Closed / Reopened; Rejected · Duplicate · Deferred · Converted to CR |
| 20 | Assigned to | Y after triage | CTO | |
| 21 | Fix version / build | Y when Fixed | Developer | |
| 22 | Root cause category | Y when Fixed | Developer | Code · Requirement ambiguity · Design · Configuration · Data · Third party |
| 23 | Retest result and date | Y when Closed | QA | Link to retest evidence |
| 24 | Regression impact | N | Developer / QA | Other areas to re-run |

## 2. Severity Scale (set by QA)
| Severity | Definition | FoodFlow examples |
|---|---|---|
| **S1 Critical** | Money wrong or lost, data exposed, or a core flow is impossible with no workaround | Charge taken but no order; refund to wrong account; customer can see another customer's address; orders stop reaching restaurants |
| **S2 High** | Core function wrong or failing, but a workaround exists or only some orders are affected | Order not auto-cancelled at 180 s (Ops can cancel by hand); COD offered at ₹801; rider offered while over cash limit |
| **S3 Medium** | Non-core function wrong, or core function works with a wrong secondary detail | Delay push not sent at +11 min; rating filter includes 3.9; stale-location label missing |
| **S4 Low** | Cosmetic, text, layout; no functional effect | Icon misaligned; spelling error in a help text |

## 3. Worked Example (illustrative – **not a real defect; no test has been run**)
| Field | Value |
|---|---|
| Defect ID | DEF-EXAMPLE |
| Title | [Payments] Late success webhook revives an order that was auto-failed at 15 min |
| Environment / build | QA · RC1 · Real timer profile |
| Linked test case | TC-PAY-012 |
| Linked requirement | US-014, BRU-27, NFR-REL-04, RCD-03 row 6 |
| Preconditions | Riya; Rasoi Junction; cart = RCD-02 example A (₹387); sandbox instrument "pending" |
| Steps | 1) Pay ₹387 by UPI (pending) 2) Wait until order shows PAYMENT_FAILED at 15:00 and auto-refund is initiated 3) At 16:00 send signed success webhook for the same payment |
| Expected | Order stays PAYMENT_FAILED; no restaurant alert; refund stands (BRU-27, RCD-03) |
| Actual | *(example)* Order moved to PLACED; Rasoi Junction alerted; refund also processed → food prepared for an order that is refunded |
| Reproducibility | Always (3/3) |
| Evidence | Event log for order, webhook payload, dashboard screenshot |
| Severity | **S1 Critical** – money and food lost |
| Priority | **P1** – blocks release |
| Business impact | Every late webhook → free food and restaurant dispute; gateway delays are common at peak |
| Classification | Defect (behaviour contradicts an approved rule) |

## 4. Defect, Requirement Gap or Change Request? (BA decision at triage)
| Question | If YES → |
|---|---|
| Does the system contradict an **approved** requirement, rule, criterion or design? | **Defect** |
| Is the requirement **silent, ambiguous or contradictory**, so both behaviours could be "right"? | **Requirement gap** → BA clarifies (DQ/RCD), updates baseline, then fixed as a defect *if* cost is small |
| Is the behaviour as specified, but someone now **wants something different or new**? | **Change request** → FF-CHG-001, impact assessed, not fixed in this cycle by default |
| Is it caused by test data, environment or a third-party sandbox? | **Not a defect – environment/data** |
