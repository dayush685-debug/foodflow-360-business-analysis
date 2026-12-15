# Defect Prioritisation Matrix

| Document Control | |
|---|---|
| Document ID | FF-DPM-001 |
| Version | 1.0 – Approved at Gate 8 |
| Owner | Ayush Dubey, Business Analyst – with Rahul Verma (QA Lead) and Arjun Rao (PO) – fictional |
| Created / Revised | 15-Dec-2026 (project calendar: Week 9) |
| Status | **Approved – Gate 8** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Used at | Daily triage, W10–W11 (FF-TST-001 §12) |

## 1. Why a matrix?
Without agreed rules, triage turns into an argument: the developer says "minor", Ops says "critical". The matrix gives a **default priority** from two facts – *how bad* (severity) and *how many / how visible* (exposure). The PO may override the default, but must give a reason, which is recorded.

## 2. Inputs
**Severity (S1–S4)** – from FF-DRT-001 §2, set by QA.

**Exposure / business impact (set by BA):**
| Level | Meaning | FoodFlow examples |
|---|---|---|
| **E1 Every order or all users of a role** | On the main path | Bill, payment, accept, dispatch, delivery OTP |
| **E2 Common** | Many orders, regularly (≈ 5–30 %) | COD orders, cancellations, refunds, peak-hour timeouts |
| **E3 Rare** | Edge case, rare timing, admin-only, < 5 % | Late webhook after 15 min, zone upload, 3rd refund failure |

## 3. Default Priority Matrix
| Severity ↓ / Exposure → | **E1 Every order** | **E2 Common** | **E3 Rare** |
|---|---|---|---|
| **S1 Critical** | **P1** fix now – blocks release | **P1** | **P1** (money/data) or P2 (other) |
| **S2 High** | **P1** | **P2** fix this release | P2 / P3 with workaround |
| **S3 Medium** | **P2** | P3 fix if time | P3 / P4 |
| **S4 Low** | P3 (P2 if legal, brand or price text) | P4 backlog | P4 |

**Priority meaning:** P1 = fix before the next build, blocks Gate 9 / go-live · P2 = fix before go-live, or before UAT if UAT depends on it · P3 = fix if capacity, else R1.1 with Sponsor acceptance · P4 = backlog.

## 4. Override Rules (always P1 regardless of the matrix)
1. Any defect where **money is charged, refunded or paid out wrongly** – even rare (QO-1).
2. Any **personal-data exposure** or security finding rated High/Critical (DPDP, CR-01).
3. Any **legal/compliance** output wrong: GST invoice, FSSAI number, consent, grievance details (CR-02, CR-04, CR-05).
4. Any defect that **blocks UAT** of a Must scenario.

**Downgrade allowed only** with: a documented workaround, Ops able to run it at pilot volume, and Sponsor acceptance recorded in the triage report.

## 5. Worked Examples (illustrative – not results)
| # | Example defect | Sev | Exposure | Default | Final | Reason |
|---|---|---|---|---|---|---|
| 1 | Bill rounds ₹386.50 down to ₹386 instead of ₹387 | S2 | E1 | P1 | **P1** | Override 1 – money; also invoice ≠ payment (CR-02) |
| 2 | COD offered when payable is ₹801 | S2 | E2 | P2 | **P1** | Override 1 – cash risk to rider and FoodFlow |
| 3 | Late webhook revives an auto-failed order (FF-DRT-001 §3) | S1 | E3 | P1 | **P1** | Money + food loss |
| 4 | Order not auto-cancelled at 180 s; Ops can cancel by hand | S2 | E2 | P2 | **P2** | Workaround exists, but Ops load at peak – must fix before go-live |
| 5 | Delay push sent at +10 instead of > 10 min | S3 | E2 | P3 | **P3** | Customer gets one extra message; no harm |
| 6 | Restaurant name misspelt on GST invoice header | S4 | E1 | P3 | **P1** | Override 3 – legal document |
| 7 | Admin zone upload crashes with 50 MB file | S2 | E3 | P3 | **P3** | Rare, admin-only, workaround: simplify the polygon |
| 8 | Rider "Arrived" message shows wrong minutes to ready | S3 | E2 | P3 | **P3** | Informational; rider still waits |
| 9 | Customer can open another customer's invoice by changing the ID | S1 | E3 | P1 | **P1** | Override 2 – data exposure |
| 10 | Veg icon colour slightly off but text label correct | S4 | E1 | P3 | **P4** | Text label carries the meaning (UI-06); PO downgrade recorded |

## 6. Triage Record Fields
Defect ID · Severity · Exposure · Default priority · Final priority · Override/downgrade reason · Decided by · Date. These columns appear in the Phase 9 Bug Triage Report.
