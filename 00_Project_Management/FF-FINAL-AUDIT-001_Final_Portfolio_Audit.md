# Final Portfolio Audit

| Document Control | |
|---|---|
| Document ID | FF-FINAL-AUDIT-001 |
| Version | 1.1 (v1.0 + defects D-10 to D-12, found after the audit; see §6) |
| Owner | Ayush Dubey, Business Analyst (audit performed with AI assistance) |
| Date | 15-Dec-2026 |
| Status | Final – **[ACTUAL]** audit of the repository; the engagement it audits is simulated |
| Related | FF-TRACKER-001, FF-FDC-001, FF-FINAL-RELEASE-001 |

> **Superseded on 24-Dec-2026 by [FF-DEEP-AUDIT-001](FF-DEEP-AUDIT-001_Deep_Audit.md).** This audit checked that IDs, links and labels existed. It did not test whether they were right, so its "High" ratings for consistency and traceability no longer stand. The text below is kept as history.

## 1. Executive Summary
The repository is **complete and internally consistent**:
- All 12 phases are present, and every one of the 142 tracked deliverables is accounted for (0 missing).
- No file is empty or unreadable.
- Every internal link and every document ID reference resolves.
- The requirement chain is intact: objective → business requirement → functional requirement → story → acceptance criterion → test → UAT.

The audit found **presentation defects, not content defects**:
- **Stale version labels:** 35 documents still said "Submitted for Gate N" after approval.
- **Missing simulated labels:** 28 approval rows from Gates 1–4 didn't say the approval was simulated.
- **Old counts:** the SRS and one set of learning notes quoted counts from before Gate 4.
- **Tracker versions:** the Version column showed the version approved at the gate rather than the current one.

All of these were corrected. No requirement, rule, test or decision was changed.

**Assessment: fit for publication**, subject to the outstanding items in §8.

## 2. Scope
| In scope | Out of scope |
|---|---|
| All 150 files in the repository at the baseline commit `4003f32`: 144 project files (123 Markdown including the root README, 10 CSV, 3 HTML, 8 Python) plus 6 portfolio files | The quality of the simulated outcomes. They are illustrative by design |
| Document control, versions, statuses, IDs, links | Whether the market facts are still current. They are labelled [SOURCED] / [PUBLIC-UNVERIFIED] as of Dec 2026 |
| Requirement alignment and traceability; testability of acceptance criteria; objective → KPI links | Rendering of HTML files in every browser |
| Honesty labelling of approvals; placeholders; secrets and personal data | |

## 3. Method
1. **Baseline.** I initialised a local git repository and committed the untouched project (`4003f32`), so every correction can be seen as a diff and undone.
2. **Automated checks.** An audit script (read-only) parsed every file. It checked:
   - encoding, empty files, CSV column consistency;
   - document-control rows, and filename vs Document ID;
   - tracker version vs document version;
   - that every `FF-` ID mentioned exists, and that every Markdown link resolves;
   - the BR register against the BRD and RTM, and the FRD against the RTM;
   - each story's business requirements and story format;
   - acceptance-criteria wording;
   - each test case's requirement reference, and Must-criterion test coverage;
   - each UAT case's requirement reference;
   - the objective → KPI mapping;
   - approval labels, placeholder text, secret patterns, emails, phone numbers and local paths.
3. **Deliverables check.** I re-ran `generate_phase12_artifacts.py`, which checks the tracker's deliverables list against the files.
4. **Manual review.** I read each automated finding in context, to separate real defects from parser artefacts (§5).
5. **Consistency sampling.** I compared key figures across documents: budget, COD cap, go-live date, story and point totals.
6. **Correction and re-check.** I applied the corrections with a logged script, re-ran the audit and the generator, and committed (`c8a95cd`).

## 4. Results by Check
| # | Check (from the brief) | Result | Evidence |
|---|---|---|---|
| 1 | All 12 phases represented | ✅ | Folders 01–12 hold between 2 and 13 files each |
| 2 | All 142 claimed deliverables exist | ✅ | FF-FDC-001: 142 listed, 130 own files, 12 revisions of existing documents, **0 missing** |
| 3 | Documents readable, not empty or corrupted | ✅ | 0 empty files; 0 encoding errors; all 10 CSV files have consistent column counts |
| 4 | Document IDs consistent | ✅ after correction | Every filename matches its Document ID. Learning notes P1–P4 used the label "Doc ID"; changed to "Document ID" |
| 5 | Version numbers consistent | ✅ after correction | See defects D-01, D-02, D-04 |
| 6 | Internal cross-references work | ✅ | 0 broken Markdown links; 0 references to non-existent document IDs |
| 7 | BRD and SRS aligned | ✅ after correction | All 31 BRs from the register appear in the BRD and the RTM. The FRD's 88 FRs equal the RTM's 88. The SRS document map said 87 FRs / 65 stories / 45 rules (D-03) |
| 8 | User stories match business requirements | ✅ | 66 stories; every one cites at least one valid BR; every Must BR has a story; all in "As a … I want … so that" form |
| 9 | Acceptance criteria testable | ✅ | 133 ID'd criteria plus 39 checklist items for 14 display stories. The checklist format is defined in FF-AC-001 "How to Read This". 16 criteria are declarative rather than Given/When/Then; each still has a measurable outcome (for example "Home loads in ≤ 2.0 s p90") |
| 10 | RTM provides traceability | ✅ | RTM v2.0: BR → objective → FR → story → use case → NFR → rule → screen → sprint. Test and UAT links are held in FF-RTT-001 and FF-UATSC-001 by design |
| 11 | Test cases map to requirements | ✅ | 192/192 cite a requirement: 185 cite a story or criterion; 7 cite a business rule or NFR (for example TC-PLT-011 → NFR-SEC-01). 123/123 Must criteria have at least one test; checklist stories are traced at story level |
| 12 | UAT scenarios map to acceptance criteria | ✅ | 46/46 UAT cases reach criteria: 20 cite them directly, 24 through a story, 2 through BR → story |
| 13 | Objectives connect to KPIs | ✅ | 8 objectives (BO-01..06, 07a, 07b) → 14 KPIs; none unmapped |
| 14 | Approvals identified as simulated | ✅ after correction | D-05 |
| 15 | No contradictory assumptions | ✅ (sampled) | Budget ₹35,89,150 / ₹35.89 L consistent in 10 places; COD cap ₹800 everywhere (₹700 appears only in a UAT step that deliberately changes the setting; ₹2,000 is the rider cash limit); go-live 26-Feb in all 5 mentions |
| 16 | No unexplained placeholders | ⚠ 1 open | The repository URL in FF-PORT-002 §2a/§2b. At audit time this was the placeholder "[repository link]"; it now reads **PENDING** and will be replaced only by a verified URL after publication (FF-FINAL-RELEASE-001 §5). Other hits are explained: synthetic survey placeholders (labelled), a CSS class name, a design-review finding already corrected |
| 17 | Secrets and personal data | ✅ | 0 tokens, keys or passwords; 0 email addresses or phone numbers; 0 local file paths. The author's name appears by design |

### Document IDs requested in the brief
| Requested | Actual |
|---|---|
| FF-PORT-002 | ✅ [Portfolio/FF-PORT-002](../Portfolio/FF-PORT-002_Resume_and_LinkedIn.md) |
| FF-CFR-001 | ✅ [12_Closure/FF-CFR-001](../12_Closure/FF-CFR-001_Client_Feedback_Report.md). §7 is the placeholder for real feedback, empty by design |
| FF-BRD-001 | ✅ [03_BRD/FF-BRD-001](../03_BRD/FF-BRD-001_Business_Requirements_Document.md) |
| FF-SRS-001 | ✅ [04_SRS/FF-SRS-001](../04_SRS/FF-SRS-001_Software_Requirements_Specification.md) |
| FF-RTM-001 | ✅ Two versions under one ID: v1.1 in `04_SRS/` (Gate 4) and v2.0 in `07_Development_Support/` (Gate 7). Both kept; v2.0 is current |
| FF-UAT-001 | ❌ **No such ID.** UAT is split across FF-UATS-001 (strategy), FF-UATP-001 (plan), FF-UATSC-001 (scenarios), FF-UATC-001 (cases), FF-UCR-001 (completion report) and FF-USO-001 (sign-off) in `10_UAT/` |
| FF-CLOSURE-001 | ❌ **No such ID.** The closure report is FF-PCR-001; the final sign-off is FF-FSO-001 (`12_Closure/`) |

No files were created under the two missing IDs: that would duplicate existing documents.

## 5. Findings Reviewed and Dismissed (parser artefacts)
| Automated finding | Why it is not a defect |
|---|---|
| 14 Must stories "without acceptance criteria" | They use the checklist format allowed by FF-AC-001, and are covered by tests at story level (FF-RTT-001: "Must stories incl. checklist-only stories 52/52") |
| 2 RTM rows with FR "–" | Rows for the Could BR (BR-29, pending D-09) and a Won't BR; no FR is expected |
| AC-039-05 missing from FF-RTT-001 | Added at Gate 10 (UAT). FF-RTT-001 is pinned to its Gate 8 baseline (lesson LL-07); the criterion came from UAT-12 (defect UDEF-02, FF-UDL-001), where it was retested |
| Tracker phase 8 row for FF-DCL-001 shows v1.1 | It is a "log update" row recording when v1.1 was made |

## 6. Defects Found and Corrected
| ID | Defect | Correction | Files |
|---|---|---|---|
| D-01 | Version rows still read "Submitted for Gate N", although the Status rows say Approved | Changed to "Approved at Gate N" (metadata only; no version bump) | 35 |
| D-02 | RTM v2.0 document labelled "Version 1.0" | "2.0 – Approved at Gate 7" | 1 |
| D-03 | SRS document map quoted pre-Gate-4 counts: 87 FRs, 65 stories, 45 rules | Corrected to 88 / 66 (243 pts) / "45 at Gate 4; 49 in v1.5". **FF-SRS-001 v1.2 → v1.3**, with a revision-history row | 1 |
| D-04 | Tracker Version column showed the version approved at the gate, not the current one | 16 rows updated to the current version; a legend explains the column | 1 |
| D-05 | 28 Gate 1–4 approval rows didn't say the approval was simulated. Later gates did | "– simulated approval" added after the approval text; tracker legend states it for all gates | 28 |
| D-06 | Phase 4 learning notes said "254 points" | 243 (FF-US-001 total). **FF-LEARN-P4 v1.0 → v1.1** | 1 |
| D-07 | Learning notes P1–P4 used the label "Doc ID" | "Document ID" | 4 |
| D-08 | The Phase 7 generator template still wrote "Submitted for Gate 7" | Template string updated. The script is kept as a record and should not be re-run (README) | 1 |
| D-09 | Mixed line endings (LF/CRLF) | `.gitattributes` added during repository preparation | – |
| D-10 | *(found after v1.0, while writing the interview package)* The case study (FF-PORT-001 §5) cited **BRU-16 / BRU-17** for refund timing. Those were the workshop's provisional IDs. In the BRD catalogue, BRU-16 is the "nearest rider" rule and BRU-17 is Ops escalation; refund timing is a note in BRD §10.4 (Appendix B maps the IDs). The audit's ID check confirmed only that each ID *exists*, not that it *means* what the citing text says | Reference corrected. **FF-PORT-001 v1.0 → v1.1.** Every rule ID cited in the portfolio and interview package was then checked against FF-BRC-001 for meaning, not just existence; no other mismatches found | 1 |
| D-11 | *(found after v1.0)* FF-LL-001 (LL-02) and FF-PCR-001 §4 said D-14 and D-16 were "raised in Phase 9". The decision log shows D-14 came from design feedback FB-09 (Phase 6) and D-16 from DQ-21 (02-Feb, Phase 7). The lesson is stronger once corrected: both decisions were open for weeks, not days | Wording corrected. **FF-LL-001 and FF-PCR-001 v1.0 → v1.1**; tracker Version column updated | 2 |
| D-12 | *(found after v1.0)* FF-FDC-001's "files in the repository" total counted git's internal `.git` files once the repository was initialised (335 shown; 148 real files outside Portfolio). The deliverable counts (142 / 130 / 12 / 0) were not affected | `generate_phase12_artifacts.py` now skips `.git` and `__pycache__`; FDC regenerated | 2 |

Commit `c8a95cd` holds all of D-01 to D-08: 67 files, 93 insertions and 90 deletions. Each changed line can be inspected with `git show c8a95cd`.

## 7. Quality Observations (not defects; no action taken)
- **Two RTMs share one ID.** That is acceptable because each carries its version, but a reader may open the old one. The README and case study link to v2.0.
- **Approved documents were edited for labels.** Metadata-only corrections carry no version bump. Content corrections (D-03, D-06) bump the version and are recorded in revision history. This audit is the record for all of them.
- **Generated documents vs generators.** The Phase 7–11 generators would overwrite approved documents if re-run. The README warns about this; only the Phase 12 script is safe to re-run.
- **Discovery evidence is thin by design:** 3 restaurant interviews, 6 riders, 60 synthetic survey answers. This is labelled throughout and acknowledged in the case study.

## 8. Outstanding Risks and Dependencies
| # | Item | Owner | Resolution |
|---|---|---|---|
| 1 | FF-PORT-002 §2b repository URL | Learner, after publication | Task 5: insert only after the push has been verified |
| 2 | FF-CFR-001 §7 has no real external feedback | Learner | Task 6 review package; record real feedback only |
| 3 | Licence not chosen | Learner | Decide before publication (affects reuse rights) |
| 4 | Market facts dated Dec 2026 | Learner | Re-check before interviews if more than 6 months old |
| 5 | The author's name is on every document | Learner | Intended for a portfolio; confirm before making the repository public |

## 9. Final Quality Assessment
| Dimension | Rating | Basis |
|---|---|---|
| Completeness | **High** | 142/142 deliverables; all 12 phases |
| Internal consistency | **High** after correction | 0 broken references; counts reconciled |
| Traceability | **High** | Unbroken chain from objective to UAT |
| Honesty labelling | **High** after correction | Every approval marked simulated; banners on every simulated record |
| External validation | **None yet** | No real reviewer has assessed the work (FF-MENTOR-REVIEW-001) |

**Conclusion:** the repository is ready for portfolio publication. It must not be described as externally validated until a real reviewer has assessed it.
