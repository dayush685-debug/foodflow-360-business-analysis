# Business Process Flowcharts – AS-IS and TO-BE

| Document Control | |
|---|---|
| Document ID | FF-PM-003 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: BP-01, BP-05 (QI-22, 23). Before that: v1.0 Approved at Gate 5 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Vikram Singh (Ops), Priya Nair (Finance), Meera Joshi (CS) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 5) |
| Status | **Approved – Gate 5 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

**AS-IS** = how stakeholders work **today** (with incumbent apps or by hand), from simulated observation (FF-MOM-002/003/005). **TO-BE** = how the process will work with FoodFlow. Each pair ends with an **improvement table**: what changed and which requirement makes it happen.

| ID | Process | Owner |
|---|---|---|
| BP-01 | Restaurant order intake | Ops (restaurant operations) |
| BP-02 | Rider pickup and hand-over | Ops (fleet) |
| BP-03 | Complaint and refund handling | CS |
| BP-04 | Restaurant onboarding | Ops (onboarding) |
| BP-05 | Payouts and COD cash reconciliation | Finance |

---

## BP-01 Restaurant Order Intake

### AS-IS (observed at RA – simulated)
```mermaid
flowchart LR
    A(["Order arrives on one of several tablets"]) --> B{"Staff hears alert?"}
    B -->|No - kitchen noise| C["Order waits unnoticed"]
    C --> D{"Platform timeout?"}
    D -->|Yes| E(["Order auto-rejected - customer refunded"])
    D -->|No| F["Staff notices late"]
    B -->|Yes| F
    F --> G{"All items in stock?"}
    G -->|No - stock not updated| H(["Reject after customer paid"])
    G -->|Yes| I["Accept on tablet"]
    I --> J["Write paper KOT for kitchen"]
    J --> K["Cook"]
    K --> L(["Pack - app not told food is ready"])
```

### TO-BE (FoodFlow)
```mermaid
flowchart LR
    A(["Order PLACED"]) --> B["Repeating alert and full-width banner"]
    B --> C{"Accepted or rejected within 3 min?"}
    C -->|No| D(["Auto-cancel, full refund, counts against restaurant"])
    C -->|Yes| E{"Can fulfil?"}
    E -->|No| F(["Reject with reason code"])
    E -->|Yes| G["Accept with prep time"]
    G --> H["Platform computes food-ready time and rider timing"]
    H --> I["Cook - extend prep once if needed"]
    I --> J(["Mark food ready - dispatch re-timed"])
    K(["Item runs out during service"]) --> L["One-tap out-of-stock"]
    L --> M(["Customers cannot order it"])
```

| Change | Effect | Requirement |
|---|---|---|
| Repeating alert until acknowledged | Fewer missed orders | US-029, NFR-PERF-03 |
| Real-time stock toggle | Fewer rejections after payment | US-026 |
| Prep time on acceptance + "food ready" | Rider timing and customer ETA become accurate | US-030, 031, 045 |
| Auto-cancel at 3 min with refund | Customer isn't left waiting | BRU-08, BRU-21 |

---

## BP-02 Rider Pickup and Hand-over

### AS-IS
```mermaid
flowchart LR
    A(["Rider accepts order soon after restaurant accepts"]) --> B["Rides to restaurant"]
    B --> C{"Food ready on arrival?"}
    C -->|No - 14 of 20 synthetic pickups| D["Waits at counter, unpaid - median 11 min"]
    D --> E["Collects food"]
    C -->|Yes| E
    E --> F["Rides to customer"]
    F --> G{"Address clear?"}
    G -->|No| H["Calls customer from personal number"]
    H --> I(["Hand over"])
    G -->|Yes| I
```

### TO-BE
```mermaid
flowchart LR
    A(["Dispatch time reached - food-ready time minus travel minus buffer"]) --> B["Offer with pickup and drop distance and earnings"]
    B --> C{"Accept within 30 s?"}
    C -->|No| D["Next eligible rider - no penalty"]
    D --> B
    C -->|Yes| E["Ride to restaurant - Google Maps"]
    E --> F["Arrive near food-ready time - wait measured"]
    F --> G["Pick up inside geofence"]
    G --> H["Customer sees live location and OTP"]
    H --> I{"Address clear?"}
    I -->|No| J["Support-relayed call - masked call in R1.1"]
    J --> K
    I -->|Yes| K(["Deliver with OTP or collect COD"])
```

| Change | Effect | Requirement |
|---|---|---|
| Dispatch timed to food-ready | Wait falls toward ≤ 8 min target | US-045, KPI-06 |
| Full offer information; no decline penalty | Informed, faster acceptance | US-038, BRU-14 |
| Relayed or masked calls | Privacy and safety | US-063, BRU-40 |
| OTP delivery | Fewer "not received" disputes | US-040 |

---

## BP-03 Complaint and Refund Handling

### AS-IS (incumbent experience, from customer interviews – simulated)
```mermaid
flowchart LR
    A(["Customer finds missing item"]) --> B["Opens chat - bot first"]
    B --> C["Explains issue several times"]
    C --> D{"Refund approved?"}
    D -->|Yes| E["Refund initiated"]
    E --> F(["No status updates for days"])
    D -->|No| G(["Customer gives up or complains publicly"])
```

### TO-BE
```mermaid
flowchart LR
    A(["Customer reports issue within 24 h"]) --> B["Selects items, optional photo"]
    B --> C["Issue linked to order in admin"]
    C --> D{"Amount within support limit of 300?"}
    D -->|Yes| E["Support approves item-level refund"]
    D -->|No| F["Ops or Finance approval"]
    F --> E
    E --> G{"Paid online?"}
    G -->|Yes| H["Refund to source via gateway"]
    G -->|No - COD| I["Collect UPI or bank details - Finance pays"]
    H --> J(["Customer sees Initiated then Processed by bank"])
    I --> J
```

| Change | Effect | Requirement |
|---|---|---|
| Item-level structured reporting | Faster triage; no repeated explanations | US-020 |
| Role-based refund limits | Speed with control | US-054, BRU-28 |
| COD refunds by UPI/bank (no wallet) | Compliant (C-06) | BRU-29 |
| Refund status by stage | Fewer "where is my refund" contacts | US-021 |

---

## BP-04 Restaurant Onboarding

### TO-BE (no FoodFlow AS-IS exists; designed from MoM-002 F-R12)
```mermaid
flowchart LR
    A(["Field executive visits restaurant"]) --> B["Collect FSSAI, PAN, GST, bank proof, signed agreement"]
    B --> C["Ops creates account and records documents in admin"]
    C --> D{"All documents verified?"}
    D -->|No| E["Request correction from restaurant"]
    E --> B
    D -->|Yes| F["Upload menu with restaurant - photos optional"]
    F --> G["Train staff on alert, accept, ready, stock toggle"]
    G --> H{"At least one complete category and test order passed?"}
    H -->|No| F
    H -->|Yes| I(["Go live"])
```
| Design choice | Reason |
|---|---|
| Ops-assisted, not self-serve, in R1.0 | Owners won't fill forms (F-R12); 25–40 restaurants is manageable by hand (D-13) |
| Test order before go-live | Proves alert, sound permission and staff training work in that kitchen |

---

## BP-05 Payouts and COD Cash Reconciliation

### TO-BE
```mermaid
flowchart TB
    subgraph Daily["Daily - COD"]
        A1(["Rider collects COD cash on deliveries"]) --> A2["App tracks cash-in-hand"]
        A2 --> A3{"At limit of 2000?"}
        A3 -->|Yes| A4["No COD offers until deposit"]
        A3 -->|No| A5["Continue"]
        A6["Rider deposits by UPI at end of day"] --> A7["Finance records deposit"]
        A7 --> A8{"Variance zero?"}
        A8 -->|No| A9(["Flag shortfall - rider acknowledges, only the shortfall is deducted from next payout - BRU-49"])
        A8 -->|Yes| A10(["Day reconciled"])
    end
    subgraph Weekly["Weekly and twice weekly - payouts"]
        B1(["Payout day"]) --> B2["Export statements CSV - gross, commission or fee, refunds, deductions, net"]
        B2 --> B3["Finance reviews exceptions"]
        B3 --> B4["Upload bank file - manual transfer"]
        B4 --> B5["Mark paid"]
        B5 --> B6(["Statement sent - in dashboard from R1.1"])
    end
```
| Control | Requirement |
|---|---|
| Rider cash limit | BRU-32, US-041 |
| Daily deposit and variance check | FR-ADM-15, US-057 |
| Restaurant payout after 24 h complaint window | BRU-39 |
| Statement totals = sum of order lines | AC-057-01 |
