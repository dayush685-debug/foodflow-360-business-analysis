# End-to-End Order Lifecycle

| Document Control | |
|---|---|
| Document ID | FF-PM-002 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: KPI-05 clock, food-wait row (QI-06, 16). Before that: v1.0 Approved at Gate 5 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Vikram Singh (Ops), Neha Kapoor (CTO) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 5) |
| Status | **Approved – Gate 5 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

The order lifecycle is the **core value stream** of FoodFlow: from the customer's intent to eat to a rated, settled order. It joins five actors. Order states and transitions are specified in FF-SRS-001 §6; this document shows **who does what, in what order, and how long each step should take.**

## 1. Swimlane Flow (happy path with exception hand-offs)

```mermaid
flowchart TB
    subgraph CUS["Customer"]
        C1(["Customer wants food"]) --> C2["Build cart and review itemised bill"]
        C2 --> C3["Pay online or choose eligible COD"]
        C7["Track rider on map"]
        C8["Share delivery OTP"]
        C9(["Rate order"])
    end
    subgraph PLT["FoodFlow Platform"]
        P1{"Payment confirmed?"}
        P2["Create order PLACED and alert restaurant"]
        P3["Compute food-ready time and dispatch time"]
        P4["Offer to nearest eligible rider"]
        P5{"Rider accepted?"}
        P6["Notify customer and restaurant of rider"]
        P7["Mark DELIVERED, log events, update earnings"]
    end
    subgraph RES["Restaurant"]
        R1{"Accepted within 3 min?"}
        R2["Prepare food"]
        R3["Mark food ready"]
        R4["Hand over to rider"]
    end
    subgraph RID["Delivery Partner"]
        D1["Accept offer"]
        D2["Travel to restaurant"]
        D3["Confirm pickup"]
        D4["Travel to customer"]
        D5["Enter OTP or collect cash"]
    end
    subgraph OPS["Ops Desk"]
        O1["Handle flagged order"]
    end
    C3 --> P1
    P1 -->|Yes| P2
    P1 -->|No| X1[["EX-01 Failed payment"]]
    P2 --> R1
    R1 -->|Accept with prep time| P3
    R1 -->|Reject or timeout| X2[["EX-02 Restaurant rejection"]]
    P3 --> R2 --> R3 --> R4
    P3 --> P4 --> P5
    P5 -->|Yes| D1
    D1 --> P6
    P5 -->|No acceptance in 5 min| O1
    O1 --> X3[["EX-03 Rider unavailable"]]
    P6 --> D2 --> D3
    R4 --> D3
    D3 --> C7
    D3 --> D4 --> C8 --> D5 --> P7 --> C9
```
*Double-bordered boxes are hand-offs to exception flows in FF-PM-006.*

## 2. Happy-Path Interaction Sequence

```mermaid
sequenceDiagram
    autonumber
    actor Customer
    participant App as Customer App
    participant FF as FoodFlow Platform
    participant PG as Payment Gateway
    participant RD as Restaurant Dashboard
    participant RA as Rider App
    Customer->>App: Confirm cart and tap Pay
    App->>FF: Create order with idempotency key
    FF->>PG: Create payment
    PG-->>Customer: Hosted checkout
    Customer->>PG: Approve UPI payment
    PG-->>FF: Success webhook - signed
    FF->>FF: Verify signature and amount, set PLACED
    FF-->>App: Confirmation with order ID
    FF-->>RD: Repeating new-order alert
    RD->>FF: Accept with prep time 20 min
    FF-->>App: Accepted - ETA shown
    Note over FF: dispatch time = food-ready time minus rider travel minus 2 min
    FF-->>RA: Offer with distances and earnings
    RA->>FF: Accept offer
    FF-->>App: Rider assigned
    RD->>FF: Food ready
    RA->>FF: Picked up - inside geofence
    FF-->>App: Live tracking and delivery OTP
    RA->>FF: Delivered with OTP
    FF-->>App: Rate your order
```

## 3. Step Timing and KPI Clocks

| # | Step | Clock starts → stops | Target [ASSUMPTION] | KPI | Escalation if missed |
|---|---|---|---|---|---|
| T-A | Checkout → order placed | Checkout start → PLACED | Median ≤ 3 min from menu open (incl. browsing) | KPI-01, 02 | – |
| T-B | Payment confirmation | Pay tap → webhook | p95 ≤ 30 s | KPI-12 | Poll at 2 min; auto-resolve at 15 min |
| T-C | Restaurant acceptance | PLACED → ACCEPTED | Median ≤ 2 min; hard stop 3 min | KPI-03, 04 | Ops flag at 2 min; auto-cancel at 3 min |
| T-D | Rider assignment | Dispatch search start → rider accepted | Median ≤ 3 min | KPI-05 | Ops alert at 5 min |
| T-E | Rider wait at pickup | Rider arrived → picked up | Median ≤ 8 min | KPI-06 | Measured (D-09) |
| T-F | Ready without rider | READY → rider assigned | – | – | Ops cancel prompt at 15 min |
| T-F2 | Food waiting for rider | READY → PICKED_UP | Median ≤ 5 min | KPI-06 guardrail | Reviewed with KPI-06 |
| T-G | Last mile | Picked up → delivered | Within ETA | KPI-09 | Delay alert at > 10 min slip |
| T-H | Total delivery time | PLACED → DELIVERED | Mean ≤ 40 min for ≤ 5 km | KPI-07, 09 | Late flag on Ops list |

### Worked example (illustrative)
| Time | Event |
|---|---|
| 19:58 | Customer pays; webhook at 19:58:20 → PLACED |
| 19:59 | Restaurant accepts, prep 20 min → FRT 20:19 |
| 20:11 | Dispatch starts (20:19 − 6 min travel − 2 min buffer) |
| 20:12 | Rider accepts (assignment time 1 min after dispatch start) |
| 20:18 | Rider arrives; 20:20 food ready and picked up (wait 2 min) |
| 20:34 | Delivered with OTP (total 36 min) |

## 4. Lifecycle Controls (what keeps the lifecycle safe)
| Control | Where | Prevents |
|---|---|---|
| Signed webhook + amount check | Payment confirmation | Fake or tampered confirmations |
| Idempotency key | Order creation, payment | Duplicate orders or charges (NFR-REL-01) |
| Acceptance timer | PLACED | Orders stuck with an inattentive restaurant |
| Eligible-rider check | Dispatch | Offers to unverified riders or riders over the cash limit |
| Pickup geofence | PICKED_UP | False "picked up" status |
| OTP at delivery | DELIVERED | "Not received" disputes |
| State machine guard | Every transition | Impossible states (e.g., delivered before pickup) |
| Event log | Every step | Unmeasurable KPIs; undiagnosable disputes |
