# Senior BA Review (Simulated)

| Document Control | |
|---|---|
| Document ID | FF-SENIOR-BA-REVIEW-001 |
| Version | 1.0 |
| Prepared by | Claude (AI), for Ayush Dubey |
| Date | 24-Dec-2026 |
| Status | **Simulated review written by AI. It is not feedback from a real hiring manager or practising BA** |
| Related | FF-DEEP-AUDIT-001 §8, FF-MENTOR-REVIEW-001 (the real review, still awaited) |

## 1. Ten questions a strict hiring manager would ask
| # | Question | Answer |
|---|---|---|
| 1 | Would you shortlist this candidate? | For a junior or trainee role, yes, if they can explain the work without notes. The documents alone no longer give a reason to reject |
| 2 | What would make you suspicious? | The volume. More than 140 documents from one person, with AI help, raises one question: how much of it do they understand? |
| 3 | What is the weakest deliverable? | The discovery evidence. Three restaurants, six riders and 60 survey answers, all invented |
| 4 | Which requirements lack depth? | BR-21 (Hindi) and BR-27 (legal), which packs GST, privacy and food safety into one requirement. The rider-app usability NFRs have designed tests but no method detail |
| 5 | Which decisions are hard to defend? | Deferring SOS and Hindi while keeping filters and ratings. Launching with 52 Must stories |
| 6 | What is missing from the stakeholder analysis? | A real marketing owner, support agents rather than only their lead, and any stakeholder who actually changed the author's mind |
| 7 | What would you challenge in the interview? | "Your KPI target was 3 minutes. Why?" Then the grace-period cost, the ₹5.50 margin, and one random RTM row |
| 8 | Does it show analytical thinking? | Yes: the capacity gap, cancellation costs, and finding that KPI-07 and KPI-08 contradicted each other |
| 9 | Does the candidate understand business impact? | Mostly. Refunds are treated as a margin problem, not only a service one. Customer acquisition cost is outside the model |
| 10 | Is it credible for a junior applicant? | Yes, as a labelled simulation. No, if presented as experience |

## 2. Scorecard
| Area | Max | Before | Now | Why points are still missing |
|---|---|---|---|---|
| Business understanding | 15 | 11 | 13 | Distance mix and targets are assumptions (−1); acquisition cost not modelled (−1) |
| Requirement engineering | 20 | 14 | 17 | Must share still 79 % (−1); BR-27 bundles too much (−1); no developer has tested buildability (−1) |
| Documentation quality | 15 | 10 | 11 | Volume (−3); long version notes and generated tables are hard to read (−1) |
| Process modelling | 10 | 6 | 8 | BPMN-style, not BPMN (−1); no real process observed (−1) |
| Stakeholder management | 10 | 6 | 6 | Everything is simulated (−3); no conflict changed the author's position (−1) |
| QA and UAT | 10 | 7 | 8 | Nothing executed (−1); five stories without UAT (−1) |
| Traceability | 10 | 6 | 8 | Story-level links (−1); two NFRs without a check (−1) |
| Communication and presentation | 10 | 5 | 8 | Spoken delivery untested (−1); interview package still very long (−1) |
| **Total** | **100** | **65** | **79** | |

The same AI that made the corrections gave this score, so read it as a checklist, not a grade. A practising BA may well score it lower.

## 3. What would raise it most
1. Interview three real restaurant owners or riders and compare the answers with FF-MOM-002 and 003.
2. Get one practising BA to complete FF-MENTOR-REVIEW-001.
3. Explain D-15, the cancellation matrix and the KPI-05 correction aloud, without notes.
4. Put ten stories in Jira and build one dashboard from the practice database.
