# Phase 11 Learning Notes – Deployment and Handover

| Document ID | FF-LEARN-P11 | Version | 1.0 | Owner | Ayush Dubey (study notes, AI-assisted) |
|---|---|---|---|---|---|

> Nothing was deployed. In an interview, say: *"In my case study I prepared the go-live and handover pack and simulated the go/no-go decision."* Never say "I deployed FoodFlow" or "I launched an app on the Play Store".

## 1. What a BA Does at Go-Live
The BA rarely presses the deploy button. The BA makes sure that **the business decision to go live is informed, and that the business can run without the project team afterwards**.

| BA activity | FoodFlow example |
|---|---|
| Close every condition from earlier gates, with evidence | D-14, D-16, OI-02 decided; UAT-36/43 re-run |
| Check that what is loaded is what was approved | 43 parameters vs the rules catalogue, which found TBD-02 open |
| Turn requirements into user instructions | Business User Manual, written per task and per role |
| Make release notes honest | 7 known issues listed with workarounds |
| Add business alerts to technical monitoring | "No orders accepted at a restaurant" matters more than CPU load |
| Make sure knowledge moves | KT with proof of understanding, not attendance |
| Prepare the decision, not take it | Go-live approval with criteria, risks and a recommendation |

## 2. Why Each Deliverable Exists
| Deliverable | Question it answers |
|---|---|
| Deployment Readiness Checklist | Is every task done, with evidence? |
| Release Notes | What exactly is going live, and what isn't? |
| Production Readiness Assessment | What is most likely to go wrong, and can we see and handle it? |
| Integration Verification | Do the production connections keep the business promises? |
| Payment Gateway Verification | Will real money move correctly on day one? |
| Hosting / Infrastructure Handover | Can the company run, restore and pay for the platform without any one person? |
| Source Code Handover | Does the company own and control its code? |
| Technical Documentation | Can BAU find, change and explain the system? |
| Business User Manual | Can each user do their job without calling the project team? |
| Knowledge Transfer Plan | Has knowledge actually moved, and how do we know? |
| Go-Live Approval | Has the right person decided, knowing the risks? |

## 3. Deployment vs Release
- **Deployment** is technical: new code on production servers.
- **Release (go-live)** is a business event: users can use it.

FoodFlow deployed on 25-Feb with the zone switched off, verified the deployment with internal accounts, and leaves the switch-on to the Sponsor's decision. This is the most useful idea in the phase. It turns "launch" from a risky technical moment into a controlled business decision, and makes the **pause** (zone off) the first rollback option.

## 4. Platforms in Plain Language
- **Google Play:**
  - publish from a company (organisation) account;
  - plan for review time, especially with background location;
  - use managed publishing to approve early and release on time;
  - use staged rollout for updates;
  - protect the upload key.
- **Apple App Store:** not in R1.0. When added, plan for App Review and TestFlight. Cross-platform code saves build effort, not testing or store effort.
- **Cloud hosting:** the business must know who owns the account, what it costs, how fast it recovers and where the data sits.
- **GitHub/GitLab:** the tool matters less than ownership. Company organisation, two owners, protected release branch, contractor access with an end date.
- **Production deployment:**
  - backward-compatible database changes;
  - deploy with a restore point;
  - smoke test with internal accounts;
  - rollback triggers decided **in advance**, with a named decision owner.

*(Store and platform rules change often. Always check the current official policy; the notes above are marked [PUBLIC-UNVERIFIED] in FF-TECH-001.)*

## 5. What Phase 11 Taught
- **Open-item logs rot.** The SRS TBD log wasn't updated after Gate 4. TBD-02 (restaurant penalty, due Week 6) was still open on launch eve. It was found only because the parameter table was **generated from the rules catalogue**, not typed by hand. Lesson: review the TBD log at every gate.
- **Simulated decisions must stay labelled all the way to the end.** The tax treatment and rates were simulated approvals. The go-live pack repeats that, so nobody mistakes them for tax advice.
- **People risk is a production risk.** The developers who wrote dispatch leave the day the product goes live. D-18 makes that visible and gives the Sponsor a choice.

## 6. Junior Mistakes
1. Treating "deployed" and "live" as the same thing, with no pause option.
2. Release notes that list only features and hide known issues.
3. A user manual that describes screens instead of tasks.
4. KT counted by meetings held, not by tasks the receiver can now do.
5. Cloud, domain or store accounts registered to an individual's email.
6. Rollback plans with no trigger and no decision owner.
7. Claiming in a portfolio that an app was deployed or published when it was a case study.

## 7. Interview Questions and Model Answers
1. **What's the BA's role in deployment?** Making the go-live decision informed: closing conditions with evidence, checking that the configuration matches approved rules, honest release notes, user manuals, KT and a go/no-go document with criteria and risks. The Sponsor decides.
2. **Deployment vs release?** Deployment puts code on servers; release exposes it to users. Separating them lets you verify in production and makes the launch a business decision, with "pause" as the first rollback option.
3. **What goes into release notes for business users?** Versions, what's new per user group, rule values in force, known issues with workarounds, what isn't included, and who to call.
4. **How do you know knowledge transfer worked?** Proof of understanding: the receiver performs the task alone, such as handling seeded incidents, preparing a payout file or deploying and rolling back a change.
5. **What do you check in a code or hosting handover as a non-technical BA?** That the company owns every account, there are at least two owners, contractors' access ends, the release branch is protected, secrets aren't in code, and requirements IDs are traceable in the tracker.
6. **Tell me about a gap you found late.** In handover I generated the configuration list from the rules catalogue and found the restaurant penalty amount had never been decided. The owners set it to zero for the pilot, and I updated the TBD log and the lessons learned. The fix for the future is a TBD review at every gate.
7. **What would make you recommend No-Go?** Any money or data risk without a workaround, an untested rollback, a blocking checklist item, or an undecided rule that changes what users are paid or charged.

## 8. Exercises
1. Write the No-Go version of FF-GLA-001 §7: which single finding would have changed the recommendation, and how would you word it to the Sponsor?
2. Draft the 3-line hypercare incident note for "restaurant tablet sleeps despite the fix".
3. For D-18, write the email to the Sponsor in under 120 words.
4. List what changes in this pack if iOS were added for city 2.
