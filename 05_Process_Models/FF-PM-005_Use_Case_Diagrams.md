# Use Case Diagrams

| Document Control | |
|---|---|
| Document ID | FF-PM-005 |
| Version | 1.0 – Submitted for Gate 5 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Neha Kapoor (CTO), Sana Sheikh (UX) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 5) |
| Status | **Approved – Gate 5 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

A use case diagram answers: **who uses the system, and for what goals?** It shows scope at a glance. The detail of each use case is in FF-UC-001.

*Notation (UML drawn in Mermaid):* circles = actors · rounded boxes = use cases · the large box = system boundary · solid line = actor participates · dotted arrow labelled **includes** = always part of · dotted arrow labelled **extends** = optional or conditional addition.

## 1. System Context – All Actors and Use Cases
```mermaid
flowchart LR
    CUS(("Customer"))
    RST(("Restaurant staff"))
    RID(("Delivery partner"))
    OPS(("Ops / Support"))
    FIN(("Finance"))
    PG(("Payment gateway"))
    MAP(("Maps service"))
    subgraph SYS["FoodFlow Platform - Pilot MVP"]
        UC01(["UC-01 Register or log in"])
        UC02(["UC-02 Discover and select restaurant"])
        UC03(["UC-03 Place and pay for order"])
        UC04(["UC-04 Process order"])
        UC05(["UC-05 Assign rider"])
        UC06(["UC-06 Deliver and track order"])
        UC07(["UC-07 Cancel order"])
        UC08(["UC-08 Report issue and get refund"])
        UC09(["UC-09 Manage menu and store"])
        UC10(["UC-10 Rate order"])
        UC11(["UC-11 Operate and configure platform"])
        UC12(["UC-12 Settle payouts and reconcile"])
    end
    CUS --- UC01
    CUS --- UC02
    CUS --- UC03
    CUS --- UC06
    CUS --- UC07
    CUS --- UC08
    CUS --- UC10
    RST --- UC01
    RST --- UC04
    RST --- UC09
    RID --- UC01
    RID --- UC05
    RID --- UC06
    OPS --- UC05
    OPS --- UC07
    OPS --- UC08
    OPS --- UC11
    FIN --- UC11
    FIN --- UC12
    UC03 --- PG
    UC08 --- PG
    UC02 --- MAP
    UC05 --- MAP
    UC06 --- MAP
```

## 2. Customer Use Cases (with include / extend)
```mermaid
flowchart LR
    CUS(("Customer"))
    subgraph SYS["FoodFlow - Customer App"]
        L(["Log in with OTP"])
        A(["Set delivery address"])
        D(["Discover restaurants"])
        S(["Search and filter"])
        P(["Place and pay for order"])
        B(["Review itemised bill"])
        PR(["Apply promo code - R1.1"])
        CO(["Pay by COD"])
        T(["Track order"])
        DA(["Receive delay alert"])
        C(["Cancel order"])
        R(["Report issue"])
        RT(["Rate order"])
    end
    CUS --- L
    CUS --- D
    CUS --- P
    CUS --- T
    CUS --- C
    CUS --- R
    CUS --- RT
    D -.->|includes| A
    S -.->|extends| D
    P -.->|includes| B
    PR -.->|extends| P
    CO -.->|extends| P
    DA -.->|extends| T
```

## 3. Restaurant and Delivery Partner Use Cases
```mermaid
flowchart LR
    RST(("Restaurant staff"))
    OWN(("Restaurant owner"))
    RID(("Delivery partner"))
    subgraph RD["Restaurant Dashboard"]
        R1(["Acknowledge new order"])
        R2(["Accept with prep time"])
        R3(["Reject with reason"])
        R4(["Extend prep time"])
        R5(["Mark food ready"])
        R6(["Toggle item stock"])
        R7(["Open, close or pause store"])
        R8(["Manage menu and prices"])
    end
    subgraph RA["Rider App"]
        D1(["Go online or offline"])
        D2(["Respond to offer"])
        D3(["Pick up order"])
        D4(["Deliver with OTP"])
        D5(["Collect COD cash"])
        D6(["View earnings"])
    end
    RST --- R1
    RST --- R2
    RST --- R3
    RST --- R5
    RST --- R6
    RST --- R7
    OWN --- R8
    OWN -.->|inherits staff use cases| RST
    R4 -.->|extends| R2
    RID --- D1
    RID --- D2
    RID --- D3
    RID --- D4
    RID --- D6
    D5 -.->|extends| D4
```

## 4. Admin Use Cases
```mermaid
flowchart LR
    OPS(("Ops executive"))
    SUP(("Support agent"))
    FIN(("Finance executive"))
    SA(("Super admin"))
    subgraph AP["Admin Panel"]
        A1(["Monitor live orders"])
        A2(["Assign or reassign rider"])
        A3(["Cancel with cause code"])
        A4(["Issue refund within limit"])
        A5(["Approve refund above limit"])
        A6(["Onboard and verify restaurant"])
        A7(["Verify rider and record orientation"])
        A8(["Configure zone, fees, limits"])
        A9(["Export payouts and reconcile COD"])
        A10(["Manage admin roles"])
        A11(["Review audit log"])
    end
    OPS --- A1
    OPS --- A2
    OPS --- A3
    OPS --- A5
    OPS --- A6
    OPS --- A7
    SUP --- A3
    SUP --- A4
    FIN --- A5
    FIN --- A8
    FIN --- A9
    SA --- A10
    SA --- A11
    A5 -.->|extends| A4
```

## 5. Scope Notes
- **Not shown as use cases (out of scope, FF-BRD-001 §5.2):** chat support, wallet, subscriptions, multi-city management.
- **R1.1 items shown for completeness:** promo code (US-011), masked calling (part of UC-06), self-onboarding (part of UC-11).
- External systems (gateway, maps) are secondary actors: the platform initiates the interaction.
