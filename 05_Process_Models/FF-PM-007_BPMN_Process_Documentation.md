# BPMN-Style Process Documentation

| Document Control | |
|---|---|
| Document ID | FF-PM-007 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: seven wrong IDs, refund timing (QI-13, 24). Before that: v1.0 Approved at Gate 5 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewers | Vikram Singh (Ops), Priya Nair (Finance), Neha Kapoor (CTO) – fictional |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 (project calendar: Week 5) |
| Status | **Approved – Gate 5 (15-Dec-2026)** – learner on the Sponsor's behalf (simulated) |

**Purpose.** This document describes FoodFlow's operating processes in a BPMN 2.0 style. Pools and lanes show who does what. Events show what starts and ends each process. Gateways show the decision points. Tasks show the work. The aim is that Ops, Finance and Engineering can all read the same model. Mermaid cannot render true BPMN notation, so §2 maps each BPMN element to the Mermaid shape used here. If a stakeholder needs formal BPMN, the same models can be redrawn in draw.io or Camunda Modeler using the BPMN 2.0 palette.

## 1. Process Architecture

| Level | Process | Owner | Documented in |
|---|---|---|---|
| L0 | **Operate the FoodFlow marketplace** | Sponsor | – |
| L1 | P1 Order-to-Delivery | Ops lead | FF-PM-002, §3.1 |
| L1 | P2 Issue-to-Resolution | CS lead | FF-PM-006 EX-05, §3.2 |
| L1 | P3 Onboard-to-Live (restaurants, riders) | Ops lead | FF-PM-003 BP-04, §3.3 |
| L1 | P4 Collect-to-Pay (payments, refunds, payouts, COD) | Finance lead | FF-PM-003 BP-05, §3.4 |
| L1 | P5 Configure-and-Govern (zone, fees, roles) | Super admin | FF-BRC-001 §3 |
| L2 | P1.1 Checkout and payment · P1.2 Restaurant acceptance · P1.3 Dispatch · P1.4 Delivery | Various | FF-PM-004 AD-01..04 |

```mermaid
flowchart LR
    L0["L0 Operate the FoodFlow marketplace"]
    L0 --> P1["P1 Order-to-Delivery"]
    L0 --> P2["P2 Issue-to-Resolution"]
    L0 --> P3["P3 Onboard-to-Live"]
    L0 --> P4["P4 Collect-to-Pay"]
    L0 --> P5["P5 Configure-and-Govern"]
    P1 --> P11["P1.1 Checkout and payment"]
    P1 --> P12["P1.2 Restaurant acceptance"]
    P1 --> P13["P1.3 Dispatch"]
    P1 --> P14["P1.4 Delivery"]
```

## 2. BPMN Element Legend (as drawn in Mermaid)

| BPMN element | Meaning | Mermaid shape used |
|---|---|---|
| Start event | Process trigger | `(( ))` circle, text starts with "Start" |
| End event | Process outcome | `(( ))` circle, text starts with "End" |
| Timer event | Time-based trigger or wait | `{{ }}` hexagon, text starts with "Timer" |
| Message event | Notification sent or received | `{{ }}` hexagon, text starts with "Msg" |
| Task | Unit of work | `[ ]` rectangle |
| Exclusive gateway (XOR) | Exactly one path is taken | `{ }` diamond |
| Parallel gateway (AND) | All paths are taken | `{ }` diamond labelled "AND" |
| Pool / lane | Organisation / role | `subgraph` |
| Sequence flow | Order of work inside a pool | solid arrow |
| Message flow | Communication across pools | dotted arrow |

## 3. Detailed Process Tables

### 3.1 P1 Order-to-Delivery
| Step | Lane | Task / event | Type | Rule / Req | Output |
|---|---|---|---|---|---|
| 1 | Customer | Place order and pay | Start → Task | UC-03 | Order PAYMENT_PENDING |
| 2 | Platform | Confirm payment | Message catch | BRU-27 | PLACED |
| 3 | Platform | Alert restaurant (AND: notify customer) | Parallel gateway | §5.5 | Alerts |
| 4 | Restaurant | Accept with prep time / reject | XOR gateway; Timer 180 s | BRU-08, 21, 24 | ACCEPTED or EX-02 |
| 5 | Platform | Compute dispatch time and search | Timer | BRU-12, 15, 16 | Offer |
| 6 | Rider | Accept offer | XOR; Timer 30 s | BRU-13 | Rider assigned or next rider |
| 7 | Restaurant | Mark ready | Task | FR-RES-09 | READY |
| 8 | Rider | Pick up | Task | FR-RID-07 | PICKED_UP |
| 9 | Rider | Deliver with OTP (COD: collect) | XOR | BRU-19, 30, 32 | DELIVERED |
| 10 | Customer | Rate | Task (optional) | BRU-36 | Rating |
| End | – | Order closed | End event | – | KPI clocks closed |

### 3.2 P2 Issue-to-Resolution
| Step | Lane | Task / event | Type | Rule | SLA |
|---|---|---|---|---|---|
| 1 | Customer | Report issue within 24 h | Start (message) | BRU-28 | – |
| 2 | Platform | Create ticket, link order | Task | FR-CUS-21, FR-ADM-14 | Instant |
| 3 | Support | Review evidence | Task | – | First response ≤ 2 h (operating hours) |
| 4 | Support | Valid? | XOR | – | – |
| 5 | Support / Ops / Finance | Approve by limit | XOR | BRU-28 | Decision ≤ 24 h |
| 6 | Platform | Refund (online) / collect details (COD) | XOR | BRU-29 | Initiate ≤ 2 h after the decision (BRD §10.4) |
| 7 | Platform | Retry failed refund; escalate after 3 failures in 24 h | Timer + XOR | BRU-47 | – |
| End | – | Resolved / Rejected | End events | – | – |

### 3.3 P3 Onboard-to-Live
| Step | Lane | Task / event | Type | Rule | SLA |
|---|---|---|---|---|---|
| 1 | Restaurant / Rider | Express interest (field sales or form) | Start | – | – |
| 2 | Ops | Collect documents (FSSAI, GST, bank / DL, RC, bank) | Task | BRU-33, 34 | – |
| 3 | Ops | Verify | XOR | BRU-33, 34 | ≤ 3 working days |
| 4 | Ops | Menu upload (restaurant) / orientation (rider) | Task | BRU-34 | – |
| 5 | Ops | Activate | Task | FR-ADM-02 (restaurant), FR-ADM-03 (rider) | – |
| End | – | Live / Rejected with reason | End events | – | LRC-01, LRC-02 |

### 3.4 P4 Collect-to-Pay
| Step | Lane | Task / event | Type | Rule | Frequency |
|---|---|---|---|---|---|
| 1 | Platform | Payout cycle closes (restaurants weekly; riders Mon/Thu) | Timer start | BRU-39 | Per BRU-39 |
| 2 | Platform | Compute restaurant and rider statements (commission, fees, deductions, COD held) | Task | BRU-24, 25, 26, 31, 39 | – |
| 3 | Finance | Reconcile gateway settlements vs orders | Task | – | – |
| 4 | Finance | Reconcile rider COD deposits vs collected | Task | BRU-32 | Daily |
| 5 | Finance | Exceptions? | XOR | – | – |
| 6 | Finance | Approve and export bank file | Task | FR-ADM-10 | – |
| 7 | Bank | Execute transfers | Message | – | Restaurants Wed; riders Mon/Thu |
| End | – | Payout complete, statement sent | End + Message | – | – |

## 4. BPMN-Like Diagram – P2 Issue-to-Resolution
```mermaid
flowchart LR
    subgraph POOL1["Pool - Customer"]
        S(("Start - issue noticed")) --> C1["Report issue with photo"]
        C9(("End - notified"))
    end
    subgraph POOL2["Pool - FoodFlow"]
        subgraph LP["Lane - Platform"]
            P1["Create ticket"]
            P5{"Payment type"}
            P6["Gateway refund"]
            P7{"Refund OK?"}
            P8{{"Timer - retry"}}
        end
        subgraph LS["Lane - Support"]
            S1["Review evidence"]
            S2{"Valid?"}
            S3{"Up to 300?"}
            S4["Approve refund"]
        end
        subgraph LF["Lane - Finance"]
            F1["Approve above limit"]
            F2["Bank transfer"]
        end
    end
    C1 -.->|message| P1
    P1 --> S1 --> S2
    S2 -->|No| C9
    S2 -->|Yes| S3
    S3 -->|Yes| S4
    S3 -->|No| F1 --> S4
    S4 --> P5
    P5 -->|Online| P6 --> P7
    P5 -->|COD| F2
    P7 -->|Yes| C9
    P7 -->|No, under 3 tries| P8 --> P6
    P7 -->|No, 3 tries| F2
    F2 -.->|message| C9
```

## 5. BPMN-Like Diagram – P4 Collect-to-Pay
```mermaid
flowchart LR
    subgraph PL["Pool - FoodFlow"]
        subgraph LPL["Lane - Platform"]
            T{{"Timer - payout cycle close"}} --> A1["Close cycle - restaurants weekly, riders Mon and Thu"]
            A1 --> AND1{"AND"}
            AND1 --> A2["Restaurant statements"]
            AND1 --> A3["Rider statements incl. COD held"]
        end
        subgraph LFI["Lane - Finance"]
            A2 --> J{"AND join"}
            A3 --> J
            J --> F1["Reconcile gateway and COD"]
            F1 --> X{"Exceptions?"}
            X -->|Yes| F2["Investigate, adjust with note"] --> F1
            X -->|No| F3["Approve, export bank file"]
        end
    end
    subgraph BK["Pool - Bank"]
        B1["Execute transfers"] --> E(("End - paid"))
    end
    F3 -.->|bank file| B1
    E -.->|statement message| R(("Restaurants and riders notified"))
```

## 6. Process KPIs and Controls

| Process | Primary KPI | Control |
|---|---|---|
| P1 | KPI-07 order completion, KPI-08 cancellations, KPI-09 delivery time | State machine (SRS §6), timers |
| P2 | No KPI in FF-OBJ-001; first response ≤ 2 h and decision ≤ 24 h (§3.2) | Approval limits (BRU-28), audit log |
| P3 | No KPI in FF-OBJ-001; verification ≤ 3 working days (§3.3), LRC-01 / LRC-02 | Go-live checklists (BRU-33, 34) |
| P4 | Payout accuracy (Finance), COD variance = ₹0 | Maker-checker on payouts, daily COD reconciliation |
| P5 | Config changes audited 100 % | Role-based access, change log (FF-BRC-001 §3) |
