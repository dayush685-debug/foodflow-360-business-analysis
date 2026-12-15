# Exception Handling Flows

| Document Control | |
|---|---|
| Document ID | FF-PM-006 |
| Version | 1.0 – Submitted for Gate 5 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Vikram Singh (Ops), Priya Nair (Finance), Meera Joshi (CS), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 5) |
| Status | **Approved – Gate 5 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

In delivery marketplaces, **the exceptions are the business**. Most cost, complaints and churn come from what goes wrong. Every exception below has six things defined: how it's **detected**, who **owns** it, what the **customer is told**, who **bears the cost**, which **KPI** records it, and how **QA tests** it.

| ID | Exception | Detected by | Owner | Cost bearer | KPI |
|---|---|---|---|---|---|
| EX-01 | Failed payment | Gateway webhook / status poll | System → Finance | – (reversal) | KPI-12 |
| EX-02 | Restaurant rejection or timeout | Restaurant action / 180 s timer | System → Ops | Restaurant | KPI-04, 08 |
| EX-03 | Delivery partner unavailable | Dispatch timers | System → Ops | FoodFlow (if cancelled) | KPI-05, 08 |
| EX-04 | Order cancellation (all sources) | Customer / restaurant / Ops action | Per rule | Per BRU-20 – 26 | KPI-08 |
| EX-05 | Refund request (complaint) | Customer issue report | CS | By cause | KPI-10 |
| EX-06 | Delayed delivery | ETA recalculation | System → Ops | – (no compensation in MVP) | KPI-09 |
| EX-07 | Customer unreachable at door | Rider at drop | Rider → Ops | Customer (prepaid) / FoodFlow (COD) | KPI-07, 08 |
| EX-08 | Rider emergency after pickup | SOS / helpline | Ops | FoodFlow | KPI-08 |

---

## EX-01 Failed Payment
```mermaid
flowchart TB
    A(["Customer taps Pay"]) --> B["Order PAYMENT_PENDING"]
    B --> C{"Gateway outcome"}
    C -->|Failure webhook| D["PAYMENT_FAILED - show reason, keep cart, offer retry or COD if eligible"]
    C -->|No webhook 2 min| E["Poll gateway status"]
    E --> F{"Result"}
    F -->|Success| G(["PLACED - continue normal flow"])
    F -->|Failed| D
    F -->|Still pending| H{"15 min elapsed?"}
    H -->|No| E
    H -->|Yes| I["PAYMENT_FAILED - auto-reverse any capture"]
    I --> J["Notify customer by push and SMS: refund initiated"]
    J --> K(["Finance sees in refund register"])
    C -->|Duplicate success webhook| L(["Ignored - idempotency key"])
```
| Aspect | Definition |
|---|---|
| Customer message | "Payment didn't go through. No money was taken. If it was, it's refunded automatically within 15 minutes." *(UX to refine wording)* |
| Rules / NFRs | BRU-27 · NFR-REL-01, REL-04 |
| Test hooks | Gateway sandbox failure, delayed webhook, duplicate webhook, tampered amount |

## EX-02 Restaurant Rejection or Timeout
```mermaid
flowchart TB
    A(["Order PLACED"]) --> B{"Restaurant response in 180 s"}
    B -->|Reject with reason| C["CANCELLED - cause restaurant"]
    B -->|No response| D["Auto-cancel - cause restaurant timeout"]
    C --> E["Full refund initiated"]
    D --> E
    E --> F["Customer notified with refund info and suggestion of similar open restaurants"]
    F --> G["Count against restaurant this week"]
    G --> H{"More than 3 this week?"}
    H -->|Yes| I(["Penalty and Ops review"])
    H -->|No| J(["Logged for KPI-04"])
    K(["Acceptance rate below 80 percent this week"]) --> L(["Ops review"])
```
| Aspect | Definition |
|---|---|
| Rules | BRU-08, 10, 11, 21, 24 |
| Prevention | Repeating alert, Ops flag at 2 min (Ops may phone restaurant), stock toggle, pause |
| Test hooks | Reject each reason code; timeout at 179 s vs 181 s; 4th cancellation in a week |

## EX-03 Delivery Partner Unavailable
```mermaid
flowchart TB
    A(["Dispatch search started"]) --> B{"Rider accepted?"}
    B -->|Yes| Z(["Normal flow"])
    B -->|No after 5 min| C["Ops alert - search continues"]
    C --> D{"Ops action"}
    D -->|Manual assign| Z
    D -->|Call riders on break| B
    D -->|Wait| E{"Food ready 15 min, still no rider?"}
    E -->|No| B
    E -->|Yes| F["Ops prompted to cancel"]
    F --> G["CANCELLED - cause no rider"]
    G --> H["Customer refunded 100 percent"]
    G --> I["Restaurant still paid for food"]
    G --> J(["Cost to FoodFlow - logged for supply planning"])
    K(["Assigned rider goes offline before pickup"]) --> L["Return order to search, flag Ops"] --> B
```
| Aspect | Definition |
|---|---|
| Business insight | Each EX-03 cancellation costs FoodFlow the full food value. Frequency is a leading indicator for rider recruitment (R-04) |
| Rules | BRU-12, 17, 25 |
| Test hooks | Zero riders online; all decline; rider goes offline after accepting |

## EX-04 Order Cancellation (consolidated view)
```mermaid
flowchart LR
    A(["Cancellation request"]) --> B{"Who and when"}
    B -->|Customer, before acceptance| R1["100 percent refund - BRU-20"]
    B -->|Customer, within 60 s of acceptance| R1b["100 percent refund - BRU-22"]
    B -->|Customer, after grace| R2["0 percent unless support override - BRU-23"]
    B -->|Restaurant, any stage| R3["100 percent - restaurant bears cost - BRU-24"]
    B -->|Ops, no rider| R4["100 percent - FoodFlow bears, restaurant paid - BRU-25"]
    B -->|Ops, after pickup incident| R5["100 percent - FoodFlow bears - BRU-26"]
    B -->|Ops, COD refused| R6["No refund needed - FoodFlow bears, COD disabled - BRU-31"]
    B -->|Ops, customer unreachable| R7["Prepaid no refund - BRU-41"]
    R1 --> N["Notify customer, restaurant with alert, rider if assigned"]
    R1b --> N
    R2 --> N
    R3 --> N
    R4 --> N
    R5 --> N
    R6 --> N
    R7 --> N
    N --> L(["Log cause code, rule, cost bearer for KPI-08"])
```
**Restaurant alert on cancellation** was added after modelling (gap G-PM-06): a restaurant that has started cooking must be actively told, not left to notice a status change.

## EX-05 Refund Request (complaint)
```mermaid
flowchart TB
    A(["Customer reports issue within 24 h"]) --> B["Issue created, linked to order and items"]
    B --> C["Support reviews - photo, order history, restaurant notes"]
    C --> D{"Valid?"}
    D -->|No| E(["Reject with reason - customer notified"])
    D -->|Yes| F{"Within support limit 300?"}
    F -->|No| G["Ops or Finance approval"]
    G --> H
    F -->|Yes| H["Approve item-level refund with cause"]
    H --> I{"Original payment"}
    I -->|Online| J["Gateway refund"]
    I -->|COD| K["Collect UPI or bank details - Finance pays"]
    J --> L{"Refund API succeeds?"}
    L -->|Yes| M(["Status visible to customer"])
    L -->|No| N["Retry automatically"]
    N --> O{"3 failures within 24 h?"}
    O -->|No| L
    O -->|Yes| P(["Finance pays by bank transfer - BRU-47"])
    K --> M
```
| Aspect | Definition |
|---|---|
| Cost allocation | Restaurant fault (wrong/missing item) → deducted from restaurant payout; delivery fault → FoodFlow |
| Rules | BRU-28, 29, 47 (new – FF-PM-009) |
| Test hooks | ₹300 vs ₹301; COD refund; repeated gateway refund failure |

## EX-06 Delayed Delivery
```mermaid
flowchart TB
    A(["Status change or 2-min timer during trip"]) --> B["Recalculate ETA"]
    B --> C{"New ETA more than 10 min later than last notified?"}
    C -->|No| D(["No message"])
    C -->|Yes| E["Push to customer with new ETA and reason category"]
    E --> F["Flag Late on Ops list"]
    F --> G{"Cause"}
    G -->|Restaurant slow| H["Ops calls restaurant"]
    G -->|No rider| I["See EX-03"]
    G -->|Rider stuck or lost| J["Ops calls rider via app details"]
    H --> K(["Logged for KPI-09"])
    I --> K
    J --> K
```
| Aspect | Definition |
|---|---|
| Customer remedy | Honest information only. **No automatic compensation in MVP** (no wallet, thin margin). CS may use cancellation override if the customer asks to cancel a badly late order |
| Rules / NFRs | BRU-44 · NFR-PERF-05 |
| Test hooks | Prep extension causing 9 vs 11 min slip; repeated small slips adding up |

## EX-07 Customer Unreachable at Door
```mermaid
flowchart TB
    A(["Rider arrives at drop"]) --> B["Customer not at door"]
    B --> C["Support-relayed call - attempt 1"]
    C --> D{"Reached?"}
    D -->|Yes| Z(["Deliver normally"])
    D -->|No| E["Wait - up to 10 min total"]
    E --> F["Attempt 2"]
    F --> G{"Reached?"}
    G -->|Yes| Z
    G -->|No| H["Ops marks undeliverable"]
    H --> I{"Payment"}
    I -->|Prepaid| J(["No refund - BRU-41 - legal wording check"])
    I -->|COD| K(["COD refusal rule BRU-31"])
```

## EX-08 Rider Emergency after Pickup
```mermaid
flowchart TB
    A(["Rider emergency - accident or vehicle failure"]) --> B["Rider calls Ops helpline - SOS button in R1.1"]
    B --> C["Ops checks rider safety first"]
    C --> D{"Can order still be delivered?"}
    D -->|Reassign possible and food OK| E["Ops reassigns nearby rider"] --> Z(["Delivered late - EX-06"])
    D -->|No| F["Cancel - BRU-26 - 100 percent refund, restaurant paid"]
    F --> G(["Incident record - insurance claim if applicable"])
```
| Aspect | Definition |
|---|---|
| Priority | Rider safety before order recovery, always |
| Stakeholder | STK-21 insurance partner (claims) |
