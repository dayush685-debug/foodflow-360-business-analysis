# Assumptions & Constraints Log

| Document Control | |
|---|---|
| Document ID | FF-ACL-001 |
| Version | 1.1 – deep-audit corrections, 24-Dec-2026: A-13 arithmetic (QI-18). Before that: v1.0 Baselined at Gate 2 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Karan Malhotra (PM) – fictional |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 2 (15-Dec-2026)** – simulated approval (living log – updated every phase) |

**Status values:** Open (not yet tested) · Supported (evidence agrees – note evidence quality) · Invalidated · Closed

## 1. Assumptions

| ID | Assumption | Origin | Status after Phase 2 | Evidence | Validate by / Owner | Linked risk |
|---|---|---|---|---|---|---|
| A-01 | Pilot = one city, one ~5 km zone | Charter | Open (working assumption; D-01 not formally decided) | – | Sponsor, Gate 2 | – |
| A-02 | 25–40 restaurants live by launch | Charter | Open – **at risk** | 3/3 simulated restaurants willing to join but as a secondary channel | Ops pipeline report, Week 6 | R-03 |
| A-03 | 40–60 riders onboarded by launch | Charter | Open – **at risk** | Riders prefer daily pay (F-D4) | Ops, Week 9 | R-04 |
| A-04 | Buy, don't build: third-party payments, maps, SMS, push | Charter | Supported | CTO agreement (simulated) | CTO, Phase 4 | – |
| A-05 | Gateway activated by Week 8 | Charter | Open | Application started AI-03 (simulated) | Finance, Week 4 | R-05 |
| A-06 | Team of ~10 available for 12 weeks | Charter | Open | – | PM | R-13 |
| A-07 | Development from Week 5 (D-04) | Charter | Open (working assumption) | – | Sponsor + CTO | R-01 |
| A-08 | Android is ≥ 85% of target customers | Phase 2 | Supported (weak – synthetic survey ≈ 89%) | MoM-004 | Real survey | – |
| A-09 | COD demand is material (≥ 25% of orders) | Phase 2 | Supported (weak – synthetic 35%) | MoM-004 | First 4 pilot weeks | – |
| A-10 | Restaurants will enter honest prep times and press "Food ready" | Phase 2 | Open – **key dependency for DH-02** | F-R6 suggests they will adjust if easy | UAT with design partners (AI-09) | R-15 |
| A-11 | Restaurants accept FoodFlow as an additional channel (no exclusivity needed) | Phase 2 | Supported (weak) | F-R1 | Further interviews (AI-08) | – |
| A-12 | Lower commission is enough to attract restaurants | Charter (DH-01) | **Invalidated (provisionally)** | F-R3 "volume matters more"; zero-commission entrant exists [SOURCED] | – | R-17 |
| A-13 | Peak load ≤ 100 orders/hour during pilot | Phase 2 | Open | Back-calculated: 40 restaurants × ~10 orders/day × ~25% in the peak hour = 100. Headroom comes from the 3× design target (NFR-CAP-01) | Ops forecast, Phase 4 | – |
| A-14 | Twice-weekly rider payouts are acceptable to most riders | Phase 2 (D-08 recommendation) | Open | Riders asked for daily (F-D4) | Rider recruitment feedback | R-04 |
| A-15 | A masked-calling provider can be integrated within budget | Phase 2 (D-10) | Open | – | CTO estimate, AI-10 | R-07 |

## 2. Constraints

| ID | Constraint | Type | Source | Impact on requirements |
|---|---|---|---|---|
| C-01 | Fixed 12-week duration; pilot live by 26-Feb-2027 | Schedule | Charter, MoM-001 Q10 | Drives MoSCoW and cut list (FF-PRIO-001 §3) |
| C-02 | Budget ≈ ₹36 L (ROM) | Financial | Charter | Buy-not-build; no native iOS |
| C-03 | No ML / data-science capability | Resource | Charter | Rules-based dispatch only |
| C-04 | FSSAI, GST (e-commerce operator), DPDP Act compliance | Regulatory | Charter | BR-27, NFR-PRIV-* |
| C-05 | No card data on FoodFlow systems | Regulatory / security | Charter | NFR-SEC-03 |
| C-06 | No stored-value wallet (RBI PPI licence) | Regulatory | Charter | Refunds go back to source; no wallet credits |
| C-07 | Commercial SMS in India must use DLT-registered sender IDs and templates **[PUBLIC-UNVERIFIED – confirm with SMS vendor]** | Regulatory | Phase 2 | FR-INT-03; template approval lead time added to plan |
| C-08 | Play Store policies restrict background location access; it must be justified and disclosed **[PUBLIC-UNVERIFIED – confirm in Play Console policy]** | Platform | Phase 2 | Rider app permission design; R-06 |
| C-09 | Date and budget fixed; scope is the only flexible dimension | Business | MoM-001 Q10 | Every new request must trade against an existing item |
