# Activity Diagrams

| Document Control | |
|---|---|
| Document ID | FF-PM-004 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: AD-04 geofence (QI-21). Before that: v1.0 Approved at Gate 5 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Rahul Verma (QA) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 5) |
| Status | **Approved – Gate 5 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

Activity diagrams show the **detailed logic inside one use case or system activity**: decisions, loops, parallel work and end states. They're the bridge between use cases (FF-UC-001) and test design (Phase 8). Every decision diamond below should become at least two test cases.

*Notation (UML activity, drawn in Mermaid):* `(( ))` start/end · rectangle = action · diamond = decision · "FORK / JOIN" nodes = work happening in parallel.

| ID | Activity | Use case | Key rules |
|---|---|---|---|
| AD-01 | Checkout and payment | UC-03 | BRU-02, 27, 30, 31, 45 |
| AD-02 | Restaurant acceptance and preparation | UC-04 | BRU-07, 08, 24 |
| AD-03 | Dispatch (rider search) | UC-05 | BRU-12 – 18, 25 |
| AD-04 | Delivery with OTP and COD | UC-06 | BRU-19, 31, 32, 41 |
| AD-05 | Customer cancellation | UC-07 | BRU-20 – 23 |

---

## AD-01 Checkout and Payment
```mermaid
flowchart TB
    S((Start)) --> A["Customer opens cart"]
    A --> B["Recalculate bill - prices, stock, fees, taxes"]
    B --> C{"Item total at least minimum order value?"}
    C -->|No| C1["Show shortfall, disable Pay"] --> A
    C -->|Yes| D{"Bill changed since last shown?"}
    D -->|Yes| D1["Show updated bill, require confirmation"] --> E
    D -->|No| E{"Payment method"}
    E -->|COD| F{"Amount within COD cap and COD enabled for customer?"}
    F -->|No| F1["Hide COD, ask to pay online"] --> E
    F -->|Yes| G["Create order PLACED"] --> Z((End - order placed))
    E -->|Online| H["Create order PAYMENT_PENDING with idempotency key"]
    H --> I["Open gateway checkout"]
    I --> J{"Webhook received?"}
    J -->|Success, signature and amount valid| G
    J -->|Failure| K["PAYMENT_FAILED, keep cart"] --> K1((End - retry possible))
    J -->|None after 2 min| L["Query gateway status"]
    L --> M{"Status"}
    M -->|Success| G
    M -->|Failed| K
    M -->|Pending| N{"15 min elapsed?"}
    N -->|No| L
    N -->|Yes| O["PAYMENT_FAILED and auto-reverse any capture"] --> K1
```

## AD-02 Restaurant Acceptance and Preparation
```mermaid
flowchart TB
    S((Start - order PLACED)) --> A["Start 180 s acceptance timer"]
    A --> FORK1["FORK"]
    FORK1 --> B["Repeat alert every 10 s until acknowledged"]
    FORK1 --> C["Ops list flags order at 2 min if not accepted"]
    B --> D{"Staff decision before timer ends?"}
    D -->|No decision| E["Auto-cancel, full refund, count against restaurant"] --> Z1((End - cancelled))
    D -->|Reject with reason| F["Cancel, full refund, count against restaurant"] --> Z1
    D -->|Accept with prep time| G["Compute food-ready time and dispatch time"]
    G --> H["Notify customer with ETA"]
    H --> I{"Prep running late?"}
    I -->|Yes and not yet extended| J["Extend by 5 or 10 min, recompute ETA and dispatch"] --> K
    I -->|No or already extended| K["Food prepared and packed"]
    K --> L["Mark food ready"]
    L --> M["Re-time dispatch if rider not yet searching"] --> Z2((End - READY))
```

## AD-03 Dispatch (Rider Search)
```mermaid
flowchart TB
    S((Start - dispatch time reached)) --> A["Build list of eligible riders within 3 km"]
    A --> B{"Any candidates?"}
    B -->|No| W["Wait 30 s and rebuild list"] --> T
    B -->|Yes| C["Rank by travel time - fallback straight-line x 1.4"]
    C --> D["Offer to top candidate, 30 s timer"]
    D --> E{"Response"}
    E -->|Accept| F["Assign rider, notify customer and restaurant"] --> Z((End - assigned))
    E -->|Decline or timeout| G["Exclude rider for 10 min for this order"]
    G --> T{"5 min since search start?"}
    T -->|Yes, first time| U["Alert Ops - search continues"] --> R
    T -->|No| R{"Food ready for 15 min with no rider?"}
    R -->|Yes| V["Prompt Ops to cancel with full refund - restaurant paid"] --> Z2((End - Ops decides))
    R -->|No| A
```

## AD-04 Delivery with OTP and COD
```mermaid
flowchart TB
    S((Start - rider assigned)) --> A["Navigate to restaurant"]
    A --> B["Tap Arrived - starts the wait clock"]
    B --> D["Collect food, tap Picked up"]
    D --> C{"Within 200 m geofence, allowing for GPS accuracy?"}
    C -->|No| C1["Refuse pickup, show message"] --> D
    C -->|Yes| FORK1["FORK"]
    FORK1 --> E["Customer sees live location and OTP"]
    FORK1 --> F["Rider navigates to customer"]
    E --> JOIN1["JOIN"]
    F --> JOIN1
    JOIN1 --> G{"Customer reachable at door?"}
    G -->|No| G1["Wait up to 10 min, 2 contact attempts via support relay"]
    G1 --> G2{"Reached?"}
    G2 -->|No| G3["Ops marks undeliverable per BRU-41"] --> Z1((End - cancelled))
    G2 -->|Yes| H
    G -->|Yes| H{"COD order?"}
    H -->|Yes| I{"Customer pays?"}
    I -->|No| I1["Ops cancels - COD refusal rule, customer COD disabled"] --> Z1
    I -->|Yes| J["Record cash, update cash-in-hand"] --> K
    H -->|No| K["Enter customer OTP"]
    K --> L{"OTP valid?"}
    L -->|Yes| M["DELIVERED, earnings updated, rating prompt"] --> Z2((End - delivered))
    L -->|No, under 3 tries| K
    L -->|No, 3 tries| N["Call Ops - override with reason"] --> M
```

## AD-05 Customer Cancellation
```mermaid
flowchart TB
    S((Start - customer taps Cancel)) --> A{"Order state"}
    A -->|PLACED| B["Refund 100 percent"]
    A -->|ACCEPTED| C{"Within 60 s grace?"}
    C -->|Yes| B
    C -->|No| D["Show refund 0 and Contact support option"]
    D --> E{"Customer contacts support?"}
    E -->|No| Z0((End - order continues))
    E -->|Yes| F{"Support overrides?"}
    F -->|No| Z0
    F -->|Yes, with reason| G["Cancel with override refund amount"]
    A -->|READY or PICKED_UP| H["Cancel not offered - support only"] --> Z0
    B --> I["Customer confirms"]
    I --> J["Cancel order, initiate refund, alert restaurant and rider"]
    G --> J
    J --> Z((End - cancelled))
```
*Note: AD-05 surfaced gap G-PM-06 (restaurant must be actively alerted when a customer cancels after acceptance). See FF-PM-009.*
