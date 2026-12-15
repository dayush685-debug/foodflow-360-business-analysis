# High-Level Project Timeline

| Document Control | |
|---|---|
| Document ID | FF-PLAN-001 |
| Version | 1.0 – Baselined at Gate 1 |
| Owner | Karan Malhotra, PM (fictional) – drafted by Ayush Dubey, BA |
| Reviewer | Neha Kapoor, Tech Lead (fictional) |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 1 (15-Dec-2026)** – simulated approval |

---

## 1. Week Calendar
| Week | Dates | Phase (BA engagement) | Gate | Notes |
|---|---|---|---|---|
| W1 | 14–18 Dec 2026 | 1 – Initiation & Scope | G1 | |
| W2 | 21–25 Dec 2026 | 2 – Requirements & Competitor Analysis | G2 | ⚠ Christmas (25-Dec) – R-08 |
| W3 | 28 Dec 2026 – 01 Jan 2027 | 3 – BRD | G3 | ⚠ New Year – R-08 |
| W4 | 04–08 Jan 2027 | 4 – SRS | G4 | |
| W5 | 11–15 Jan 2027 | 5 – Process Models | G5 | **Sprint 0 starts** (recommended) |
| W6 | 18–22 Jan 2027 | 6 – Wireframes & UI/UX | G6 | Sprint 1 |
| W7 | 25–29 Jan 2027 | 7 – Development Support | – | Sprint 1 · ⚠ 26-Jan Republic Day |
| W8 | 01–05 Feb 2027 | 7 – Development Support | G7 | Sprint 2 |
| W9 | 08–12 Feb 2027 | 8 – QA Strategy & Test Cases | G8 | Sprint 2 |
| W10 | 15–19 Feb 2027 | 9 – QA Validation | G9 | Sprint 3 (hardening, bug fix) |
| W11 | 22–26 Feb 2027 | 10 – UAT (22–24) · 11 – Deployment (25–26) | G10, G11 | Code freeze 22-Feb |
| W12 | 01–05 Mar 2027 | 12 – Post-Launch & Closure | G12 | Hypercare |

## 2. The timeline challenge (R-01) – BA recommendation
The engagement plan as given places development support in Weeks 7–8 only. Read literally, that means four interfaces, a dispatch engine and four integrations built in **10 working days** (9 after the Republic Day holiday). That will not happen in practice.

**Recommendation (D-04):** keep the BA phase sequence (it's how the documentation matures) but let **build start in Week 5** once the SRS is baselined, running in parallel with process modelling and design:

| Sprint | Weeks | Focus |
|---|---|---|
| Sprint 0 | W5 | Environments, CI/CD, architecture, data model, gateway sandbox, auth (design-independent work) |
| Sprint 1 | W6–W7 | Restaurant menu & order flow, customer browse/cart, backend APIs |
| Sprint 2 | W8–W9 | Checkout/payment, dispatch, rider app, tracking, admin core |
| Sprint 3 | W10 | Hardening, defect fixing, ratings, reports |
| Freeze | W11 | UAT fixes only; release |

This is a hybrid model: **stage gates for documents and approvals, iterations for build.** Even so, the timeline is aggressive and only works with the thin MVP scope in FF-SCOPE-001.

## 3. Gantt View

```mermaid
gantt
    title FoodFlow MVP – 12-Week Plan (recommended hybrid model)
    dateFormat  YYYY-MM-DD
    axisFormat  %d-%b
    section BA Phases
    P1 Initiation & Scope          :p1, 2026-12-14, 5d
    P2 Requirements & Competitors  :p2, 2026-12-21, 5d
    P3 BRD                         :p3, 2026-12-28, 5d
    P4 SRS                         :p4, 2027-01-04, 5d
    P5 Process Models              :p5, 2027-01-11, 5d
    P6 Wireframes & UI/UX          :p6, 2027-01-18, 5d
    P7 Development Support         :p7, 2027-01-25, 10d
    P8 QA Strategy                 :p8, 2027-02-08, 5d
    P9 QA Validation               :p9, 2027-02-15, 5d
    P10 UAT                        :p10, 2027-02-22, 3d
    P11 Deployment & Handover      :p11, 2027-02-25, 2d
    P12 Post-Launch & Closure      :p12, 2027-03-01, 5d
    section Build (recommended)
    Sprint 0                       :s0, 2027-01-11, 5d
    Sprint 1                       :s1, 2027-01-18, 10d
    Sprint 2                       :s2, 2027-02-01, 10d
    Sprint 3 Hardening             :s3, 2027-02-15, 5d
    section Parallel business tracks
    Gateway merchant onboarding    :g1, 2026-12-21, 35d
    Restaurant onboarding pipeline :g2, 2026-12-21, 60d
    Rider recruitment              :g3, 2027-01-18, 35d
    section Gates
    G1 Charter & Scope             :milestone, 2026-12-18, 0d
    G4 SRS                         :milestone, 2027-01-08, 0d
    G6 Design                      :milestone, 2027-01-22, 0d
    G10 UAT Sign-off               :milestone, 2027-02-24, 0d
    G11 Go-Live                    :milestone, 2027-02-26, 0d
    G12 Closure                    :milestone, 2027-03-05, 0d
```

## 4. Critical Path (simplified)
SRS baseline (G4) → Sprint 0 → Payment & dispatch build (Sprint 2) → System testing → UAT → Play Store release → Go-live.

Off-path but **launch-blocking** business tracks: gateway activation (R-05), ≥ 25 restaurants live (R-03), ≥ 40 riders onboarded (R-04). A perfect app with no restaurants is not a launch.
