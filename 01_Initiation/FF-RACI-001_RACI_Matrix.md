# RACI Matrix

| Document Control | |
|---|---|
| Document ID | FF-RACI-001 |
| Version | 1.0 – Baselined at Gate 1 |
| Owner | Ayush Dubey, Business Analyst |
| Reviewer | Karan Malhotra, PM (fictional) |
| Approver | Arjun Rao, Sponsor (fictional) |
| Created / Revised | 15-Dec-2026 / 15-Dec-2026 |
| Status | **Approved – Gate 1 (15-Dec-2026)** – simulated approval |

**R** = Responsible (does the work) · **A** = Accountable (owns the outcome; exactly **one** per row) · **C** = Consulted (two-way input before) · **I** = Informed (one-way update after)

**Roles:** SP Sponsor · PM Project Manager · BA Business Analyst · TL Tech Lead/CTO · OPS Ops Head · FIN Finance & Compliance · CS Support Lead · UX Designer · QA QA Lead · DEV Dev Team · EXT Restaurant / Rider / Customer panels

| # | Activity / Deliverable | SP | PM | BA | TL | OPS | FIN | CS | UX | QA | DEV | EXT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Project charter | **A** | R | R | C | C | C | I | I | I | I | – |
| 2 | Scope definition & in/out matrix | **A** | C | R | C | C | C | I | I | I | I | – |
| 3 | Budget estimate | **A** | R | C | C | I | C | – | – | – | – | – |
| 4 | Risk register | I | **A** | R | C | C | C | C | C | C | I | – |
| 5 | Stakeholder interviews & requirement elicitation | I | I | **A/R** | C | C | C | C | C | I | I | C |
| 6 | Competitor & gap analysis | C | I | **A/R** | C | C | I | I | C | – | – | – |
| 7 | BRD | **A** | C | R | C | C | C | C | I | I | I | – |
| 8 | SRS, user stories & acceptance criteria | I | I | **A/R** | C | C | C | C | C | C | C | – |
| 9 | Requirement traceability matrix (RTM) | I | I | **A/R** | C | – | – | – | – | C | C | – |
| 10 | Business process models & user flows | I | I | **A/R** | C | C | C | C | C | I | I | C |
| 11 | Wireframes & UI design | C | I | C | C | C | – | – | **A/R** | I | C | C |
| 12 | Solution architecture & integrations | I | I | C | **A/R** | – | C | – | – | C | R | – |
| 13 | Payment gateway merchant onboarding | I | C | I | C | – | **A/R** | – | – | – | – | – |
| 14 | Backlog prioritisation (Product Owner – note 1) | **A** | R | R | C | C | – | – | C | C | C | – |
| 15 | Development | I | C | C | **A** | – | – | – | C | C | R | – |
| 16 | Change request analysis & approval | **A** (approves) | R | R (impact analysis) | C | C | C | – | – | C | C | – |
| 17 | Test strategy & test cases | I | I | C | C | – | – | – | – | **A/R** | C | – |
| 18 | System / regression testing | I | I | C | C | – | – | – | – | **A/R** | R | – |
| 19 | UAT planning & coordination | C | C | R | C | **A** | C | C | – | C | I | R |
| 20 | UAT sign-off | **A** | I | C | C | R | R | C | – | I | I | C |
| 21 | Restaurant & rider onboarding (operational) | I | I | I | – | **A/R** | C | – | – | – | – | C |
| 22 | Deployment & go-live | **A** (go/no-go) | R | C | R | C | C | I | – | C | R | I |
| 23 | Training & user manuals | I | C | R | C | **A** | C | R | – | – | – | I |
| 24 | Knowledge transfer & handover | I | **A** | R | R | C | C | C | – | C | R | – |
| 25 | Post-launch KPI review | **A** | C | R | C | R | R | C | – | – | – | – |
| 26 | Project closure report | **A** | R | R | C | C | C | I | I | I | I | – |

### Notes
1. **Product Owner:** in this startup the Sponsor acts as Product Owner (owns backlog priority). The BA and PM prepare the backlog; the Sponsor is accountable. *Risk:* the CEO has limited time → R-12 (decision latency). Mitigation: a 30-min weekly backlog decision slot and a delegated PO proxy (Ops Head) for operational stories.
2. **"A/R"** means the same role is both accountable and does the work – common for BA-owned artefacts.
3. **One A per row** is enforced. Row 22 has "A (go/no-go)" with the Sponsor; PM, TL and DEV are R for execution.
4. Row 19 vs 20: the BA *coordinates* UAT, but the **business** (Ops Head) is accountable for UAT and the Sponsor signs off. A BA should never sign off UAT on the business's behalf.
