# Source Code and Repository Handover Checklist

| Document Control | |
|---|---|
| Document ID | FF-SCH-001 |
| Version | 1.0 – Submitted for Gate 11 |
| Owner | Neha Kapoor, CTO (fictional) |
| Prepared with | Ayush Dubey, BA |
| From → To | Project team incl. 2 contract developers → FoodFlow BAU engineering |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: 25-Feb-2027) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |
| Requirement | NFR-MNT-01 – code in version control, documented APIs, automated build, handed over at Phase 11 |

> ⚠ **[SIMULATED] – NO SOURCE CODE EXISTS.** This case study produced documents, not software. Repository names, tags and checks below are illustrative. The **only real repository** in this engagement is the documentation folder of the case study itself.

## 1. Git Hosting: GitHub or GitLab?
Both are acceptable. The BA does not choose the tool, but makes sure the **business conditions** are met whichever one the CTO picks:

| Business condition | Why |
|---|---|
| The organisation account belongs to FoodFlow, not to a developer | The company must own its intellectual property and access |
| At least 2 company owners (CTO + Sponsor) | No single person can lock the company out |
| Contractors are members with limited roles and an end date | Access ends when the contract ends |
| Branch protection and reviews on the release branch | Nobody can push untested code to production |
| CI/CD runs from the repository | Builds can be reproduced without one person's laptop |

**FoodFlow choice [SIMULATED]:** GitHub organisation `foodflow-tech` (private repositories). GitLab would meet the same conditions.

## 2. Repositories
| Repository | Contents | Release tag |
|---|---|---|
| `foodflow-backend` | Services: auth, catalogue, orders, pricing, payments, dispatch, finance, notifications, events, config/audit | v1.0.0 (RC2.3) |
| `foodflow-mobile` | One cross-platform codebase producing the customer app and the rider app (D-02: iOS can follow) | customer-1.0.0 (RC2.1), rider-1.0.0 (RC2.2) |
| `foodflow-web` | Restaurant dashboard and admin panel | v1.0.0 (RC2.3) |
| `foodflow-infra` | Infrastructure-as-code, CI/CD pipeline definitions, runbooks | v1.0.0 |

## 3. Checklist
| ID | Check | Evidence | Status |
|---|---|---|---|
| C1 | Organisation owned by the company; 2 owners; MFA required for all members | Org settings | Done |
| C2 | Release tags created and **signed**; release branch `release/1.0` protected (review required, CI must pass, no force push) | Branch rules | Done |
| C3 | CI builds every component from a clean checkout; build reproducible by an in-house developer (done live in KT-04) | CI run log | Done |
| C4 | CD pipeline deploys to staging automatically and to production only with a manual approval by the CTO | Pipeline config | Done |
| C5 | README per repository: purpose, local setup, how to run tests, how to release | Files | Done |
| C6 | API documentation (OpenAPI) generated from code and published internally | `/docs/api` | Done |
| C7 | **Secrets scan** of the full history: no keys, passwords or tokens in code; any found earlier were rotated | Scan report | Done – 1 old staging key found in history, rotated 24-Feb |
| C8 | Open-source licence check of all dependencies; no licence that would force FoodFlow to publish its code | Licence report | Done |
| C9 | **App signing:** Play App Signing enabled; the upload key is in the company vault with 2 custodians, not on a developer laptop | Vault entry | Done |
| C10 | Automated tests (unit + API + smoke) in CI; regression suite from FF-RGC-001 automated where possible | CI | Done (smoke automated; AC-039-05 case to add – DRC B7) |
| C11 | Database migration scripts versioned in the repository | `/migrations` | Done |
| C12 | Known technical debt listed with owner (e.g., DEF-018 API page size, shared eligibility check refactor after DEF-004) | `TECH_DEBT.md` | Done |
| C13 | Third-party SDKs listed (gateway SDK, maps SDK, FCM) with versions; data they collect declared in the Play data-safety form | SDK list | Done |
| C14 | **IP assignment:** contract developers' agreements assign code ownership to FoodFlow | Contracts (Legal) | Done **[ASSUMPTION – clause confirmed by Legal; not verified in this case study]** |
| C15 | Contractor access: write access removed at code freeze; membership removed on contract end date | Org audit log | Done / scheduled |
| C16 | Issue tracker and backlog (R1.1 items, deferred defects, CHG-02..12) move with the code | Tracker | Done |

## 4. What the BA Checks Personally
The BA is not a code reviewer. The BA checks that the **requirements trail survives the handover**:
- Each R1.0 story ID (US-xxx) appears in the issue tracker, so a developer can find the code for a requirement.
- The rules catalogue parameters (FF-BRC-001) match the configuration keys in the code (FF-TECH-001 §6).
- Deferred defects and approved change requests are in the backlog with their IDs, so they cannot be lost.

## 5. Acceptance [SIMULATED]
| Role | Name (fictional) | Statement | Date |
|---|---|---|---|
| Handing over | Contract developers | Code, build and pipeline walkthrough done (KT-04) | 25-Feb |
| Receiving | Neha Kapoor, CTO | Accepts; C14 confirmed by Legal | 25-Feb |
| Traceability check | Ayush Dubey, BA | §4 checks done | 25-Feb |
