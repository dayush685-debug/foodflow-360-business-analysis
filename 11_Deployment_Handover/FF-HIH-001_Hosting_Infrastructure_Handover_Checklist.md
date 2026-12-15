# Hosting and Infrastructure Handover Checklist

| Document Control | |
|---|---|
| Document ID | FF-HIH-001 |
| Version | 1.0 – Submitted for Gate 11 |
| Owner | Neha Kapoor, CTO (fictional) |
| Prepared with | Ayush Dubey, BA (structure, business checks) |
| Handed over **from** | Project delivery team, including the 2 contract developers (D-13 / D-15) |
| Handed over **to** | FoodFlow BAU engineering: CTO (accountable) and in-house on-call developers |
| Approver | Arjun Rao, Sponsor (fictional) |
| Written | 15-Dec-2026 (project calendar: 25-Feb-2027) |
| Status | **Approved – Gate 11** – learner, on the Sponsor's behalf (simulated), 15-Dec-2026 |

> ⚠ **[SIMULATED]** No cloud account, environment or infrastructure exists. Statuses are illustrative. The cloud provider is intentionally not named: the SRS leaves it to the CTO ("managed cloud, India region").

## 1. What "Handover" Means Here
FoodFlow built R1.0 with its own team plus two contract developers. After go-live, **the company must be able to run, fix and pay for the platform without any individual project member**. The test of a good handover: *if any one person left tomorrow, could FoodFlow still deploy a fix, restore a backup and pay the cloud bill?*

## 2. Ownership and Access
| ID | Check | Why it matters | Status |
|---|---|---|---|
| H-01 | Cloud account owned by **FoodFlow Technologies Pvt Ltd**, billed to the company card; root/owner login uses a company role mailbox, not a personal email | Accounts opened by individuals are the most common handover failure | Done |
| H-02 | Owner/root credentials: MFA on; stored in the company vault; 2 named custodians (CTO, Sponsor) | No single point of failure | Done |
| H-03 | Every person has a **named** login with least-privilege roles; no shared accounts | Audit; DPDP accountability | Done |
| H-04 | Access list reviewed: contract developers moved to read-only now; **removed** on their contract end date | Former contractors with production access is a security risk | Done (read-only) / removal scheduled |
| H-05 | Domain registrar and DNS account owned by the company, with auto-renew | An expired domain takes the whole product down | Done |

## 3. Environments
| Environment | Purpose | Data | Status |
|---|---|---|---|
| Dev | Development | Synthetic | Kept |
| QA | System test | TD-1 synthetic | Kept for regression |
| UAT | Business acceptance | UD-1 (fictional participants) | **Scaled down** after hypercare; UAT data with participants' phone numbers deleted by 31-Mar (DPDP) |
| Staging | Release rehearsal, restore drills | Masked copy, no real personal data | Kept |
| Production | Live pilot, India region | Real | Live from go-live |

| ID | Check | Status |
|---|---|---|
| H-06 | All environments built from infrastructure-as-code scripts held in the repository (FF-SCH-001); production can be rebuilt from scripts | Done |
| H-07 | Production data and secrets **never** copied to dev, QA or UAT | Done |

## 4. Network, Certificates and Domains
| ID | Check | Status |
|---|---|---|
| H-08 | TLS 1.2+ only (NFR-SEC-01); certificates auto-renew, with an alert 21 days before expiry | Done |
| H-09 | Admin panel reachable only with a login and MFA; no public database endpoints | Done |
| H-10 | Webhook endpoint public, but accepts signed requests only (FF-PGV-001 PG-08) | Done |

## 5. Data, Backup and Recovery
| ID | Check | Target | Status |
|---|---|---|---|
| H-11 | Automated database backups + point-in-time recovery | RPO ≤ 1 h (NFR-REC-01) | Done |
| H-12 | Restore drill in staging (23-Feb): full restore and application check | RTO ≤ 4 h – achieved in 2 h 10 min | Done |
| H-13 | Encryption at rest for database and file storage; KYC documents in a private store, visible only to authorised admin roles (NFR-SEC-02) | – | Done |
| H-14 | Retention: location history ≤ 90 days (NFR-PRIV-03, legal to confirm); deletion requests processed per US-004 | – | Done (job scheduled) |
| H-15 | Backup copies kept in India region | Data residency preference (SRS §2.4) | Done |

## 6. Monitoring, Alerts and On-Call
| ID | Check | Status |
|---|---|---|
| H-16 | Uptime and error-rate monitoring on APIs, dashboard and admin | Done |
| H-17 | Business alerts (no orders accepted, payment failures, offer delay, stuck orders) – list in FF-TECH-001 §7 | Done |
| H-18 | Alerts go to the on-call phone, not just email; hypercare rota 10:00–01:00 | Done |
| H-19 | Logs retained 30 days; no personal data (phone, full address) in logs (NFR-PRIV-02) | Done |

## 7. Cost
| ID | Check | Status |
|---|---|---|
| H-20 | Monthly budget ₹40,000 per environment (FF-BUDGET-001) with alerts at 80 % and 100 % to CTO and Finance | Done |
| H-21 | Third-party usage costs (maps, SMS, push) visible in one monthly cost sheet owned by Finance | Done |
| H-22 | Non-production environments scheduled to scale down out of hours | Done |

## 8. Runbooks Handed Over
| Runbook | Location | Owner |
|---|---|---|
| Deploy a release / hotfix | FF-TECH-001 §5 | CTO |
| Roll back a release | FF-TECH-001 §5.3 | CTO |
| Restore the database | Repository `/docs/runbooks/restore.md` | CTO |
| Rotate a leaked secret | Repository `/docs/runbooks/secrets.md` | CTO |
| Respond to a business alert | FF-TECH-001 §7 | Ops + on-call developer |

## 9. Handover Acceptance [SIMULATED]
| Role | Name (fictional) | Statement | Date |
|---|---|---|---|
| Handing over | Contract developers (2) | Walkthrough given; questions answered (FF-KTP-001 KT-04) | 25-Feb |
| Receiving – accountable | Neha Kapoor, CTO | Accepts; H-04 removal date confirmed | 25-Feb |
| Business check | Ayush Dubey, BA | Business-relevant checks (H-01, 05, 14, 17, 20, 21) reviewed | 25-Feb |

**Summary:** 22 checks, 22 done; H-04 contractor removal scheduled for their contract end date [SIMULATED].
