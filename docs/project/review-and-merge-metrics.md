# Review, Reviewer and Merge Metrics

**Snapshot date:** 2026-12-22  
**Repository:** `Interested-Deving-1896/New-Democratic-Green-Liberal-Socialist-Party_NDGLSP`  
**Purpose:** Make review status measurable, keep routine work moving, and prevent an unmanaged PR/MR backlog.

This register is an operational snapshot, not evidence that any proposal has been independently reviewed, legally validated, adopted by members, or approved for launch. Refresh it from live GitHub data whenever it is used for a release or merge decision.

## 1. Review model

Use two review lanes:

### Lane A — routine, low-risk changes

Examples: spelling/formatting, non-substantive documentation corrections, metadata, isolated tests, and reversible maintenance that does not alter policy, legal interpretation, privacy obligations, financial controls, security boundaries, credentials, or production behaviour.

Required before merge:
1. Author completes and records a self-review checklist against the exact head SHA.
2. Applicable automated checks pass; missing or unavailable checks are recorded as **unverified**, never as passing.
3. Diff is scoped, understandable, and free of secrets or personal data.
4. No unresolved blocking comments or known regressions.
5. An authorized maintainer may merge under the repository's actual permissions and branch rules.

A self-review is an author attestation only. It is not an independent approval and must not be entered as one.

### Lane B — material or high-impact changes

Examples: constitution and governance, policy positions, election or party-registration research, legal/privacy/financial controls, personal-data handling, security-sensitive automation, credentials, external integrations with write privileges, public launch, production activation, and any regulated activity.

Required before merge or adoption:
1. Author self-review and relevant automated validation.
2. Independent human review by someone other than the author.
3. Domain review where appropriate (legal, privacy, finance, security, accessibility, or technical).
4. Explicit human decision/adoption where the content is a policy or governance proposal.

Automation, the author, and a passing CI run do not replace independent or domain review. Legal research remains informational until checked against current primary sources by a qualified reviewer.

## 2. GitHub platform constraint

GitHub does not allow a pull-request author to approve their own pull request. An author can document a self-review in the PR description or a comment, but that is not an approval review. Repository owners/administrators may have platform-level ability to merge without a qualifying approval depending on repository rules; that capability must not be represented as an approval or used to bypass Lane B requirements.

This policy does not change repository branch protection, rulesets, required checks, or bypass permissions. Those settings must be inspected and changed separately by an authorized repository administrator after their consequences are understood.

## 3. Author self-review checklist

Record the following in the PR description or a comment:

- [ ] I reviewed the complete diff at head SHA: `<sha>`.
- [ ] The change matches the stated scope and does not include unrelated files.
- [ ] Tests/checks were run; each result is linked or marked **unverified**.
- [ ] No secrets, credentials, personal data, or live member/elector/donor records are included.
- [ ] Documentation distinguishes proposals from adopted decisions and verified law.
- [ ] Risks, limitations, and follow-up work are recorded.
- [ ] Required independent/domain review has been obtained, or the PR is explicitly classified Lane A.
- [ ] Merge authority and merge decision are recorded separately from review status.

## 4. Live pull-request review matrix

Snapshot based on the open-PR listing and review-submission queries on 2026-12-22. Every listed PR was reported open and draft. The review API returned an empty review list for each PR queried. Therefore, **0 recorded submitted reviews** and **0 recorded independent approvals** were observed in this snapshot. This does not mean that no one has read or discussed the changes outside GitHub's formal review mechanism.

| PR | Scope | Author | Formal reviews | Independent approval | Lane / next gate |
|---:|---|---|---:|---:|---|
| #1 | Founding blueprint and governance documentation | Interested-Deving-1896 | 0 | 0 | B — independent governance review |
| #2 | FSA project integration and development roadmap | Interested-Deving-1896 | 0 | 0 | A/B — self-review + CI; independent technical review if workflow/security behaviour changes |
| #4 | British Columbia party registration and finance research | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #5 | Ontario party finance and municipal-election separation | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #6 | Alberta party registration and finance safeguards | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #7 | Saskatchewan party registration and finance safeguards | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #8 | Manitoba party registration and finance | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #9 | Nova Scotia party registration and finance safeguards | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #10 | Federal party registration and privacy requirements | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal/privacy review |
| #11 | Prince Edward Island party finance and municipal finance | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #12 | New Brunswick party registration and political finance | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #13 | Newfoundland and Labrador party registration and finance | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #14 | Quebec provincial and municipal party authorization | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal/privacy review |
| #15 | Yukon party registration and finance | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #16 | Northwest Territories consensus model and candidate finance | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #17 | Nunavut candidate-centred election finance | Interested-Deving-1896 | 0 | 0 | B — current primary-source/legal review |
| #18 | Canada-wide party registration and finance comparison | Interested-Deving-1896 | 0 | 0 | B — cross-jurisdiction legal review |
| #19 | Corrective revert of unintended privacy-document additions on main | Interested-Deving-1896 | 0 | 0 | A with extra diff verification; confirm exact two-file corrective scope and dependency on #20 |
| #20 | Privacy and data-governance architecture / PIA template | Interested-Deving-1896 | 0 | 0 | B — independent privacy/legal review |
| #21 | Policy development framework and plank template | Interested-Deving-1896 | 0 | 0 | B — independent governance/policy review |
| #22 | Constitution and internal governance procedures | Interested-Deving-1896 | 0 | 0 | B — independent governance/legal review |
| #23 | Disabled-by-default digital privacy controls | Interested-Deving-1896 | 0 | 0 | B — independent privacy/security review and test evidence |
| #24 | Project review, decision and release gates | Interested-Deving-1896 | 0 | 0 | B — independent governance/security review |
| #25 | Founding-source traceability register | Interested-Deving-1896 | 0 | 0 | B — source/primary-law verification and independent review |

**Issue #3** is the end-to-end readiness tracker, not a pull request, and is not included in the PR count.

## 5. Metrics and service targets

| Metric | Snapshot / target |
|---|---|
| Open draft PRs in this snapshot | 24 |
| PRs with a submitted formal review | 0 |
| PRs with recorded independent approval | 0 |
| PRs with author self-review attestation recorded in this matrix | 0 (not yet audited per PR) |
| PRs with verified passing CI in this matrix | Not established; query evidence is incomplete |
| Routine Lane A triage target | Within 2 working days |
| First reviewer response target for Lane B | Within 5 working days |
| Stale PR triage | Every 7 days; rebase, split, close as superseded, or record a blocker |
| Maximum routine PR size | Prefer one cohesive concern; split unrelated work |
| Review freshness | Re-check the exact head SHA before merge |

Targets are workflow goals, not promises or claims about current performance.

## 6. Backlog flow rules

1. Keep one active PR per cohesive deliverable; avoid opening a new PR when an existing appropriate PR can be updated.
2. Prefer short, reviewable PRs over large stacked chains. Where a stack is unavoidable, show the dependency order and do not merge a child before its base is merged.
3. Triage every open PR weekly: **Ready for Lane A**, **Awaiting independent review**, **Awaiting domain review**, **Blocked by CI**, **Blocked by dependency**, **Needs author revision**, or **Close/supersede**.
4. Do not mark a PR reviewed because it is mergeable, draft, has comments, or has passing checks.
5. Do not mark CI as passing when no workflow run or required check is available; use **unverified**.
6. Merge Lane A changes promptly once their checklist and checks are complete. Lane B remains draft or otherwise visibly blocked until its required review is obtained.
7. Close duplicate or superseded PRs with a reason and preserve the replacement link; do not leave abandoned branches in the active queue.
8. Update this matrix from live GitHub review, check, and merge data. Record reviewer identity, review state, date, reviewed head SHA, and whether the reviewer is independent of the author.

## 7. NDGLSP safeguards retained

This workflow does not authorize collecting personal data, accepting or moving funds, fundraising, fiscal hosting, entity or party registration, statutory filings, candidate endorsements, election/campaign activity, public launch, or production activation. Constitutional, policy, legal, privacy, and finance documents remain drafts until competent human review and adoption. No PR is merged solely to improve a backlog metric.

## 8. Official platform reference

- GitHub Docs — [Approving a pull request with required reviews](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/approving-a-pull-request-with-required-reviews): PR authors cannot approve their own pull requests; repository owners/administrators may have the ability to merge without an approving review.
- GitHub Docs — [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets): required approvals, review freshness, and other merge controls.

**Status:** Working process proposal committed on the founding-blueprint PR branch for review. It does not change GitHub repository settings or merge any PR.


## 9. Live refresh — 22 December 2026, 15:08 Pacific

A fresh open-PR listing returned **24 open PRs**, all marked draft and all reported mergeable at the time of the query. This is a mergeability snapshot only; it does not establish passing checks, approval, or readiness to merge.

Targeted live rechecks:
| PR | Current head SHA (short) | Formal reviews | `pull_request` workflow runs | Current interpretation |
|---:|---|---:|---:|---|
| #1 | `2eef1d0` | 0 | 0 | Lane B; independent governance review and validation evidence remain outstanding. |
| #19 | `dfbb2d3` | 0 | 0 | Lane A candidate; exact two-file corrective scope confirmed, but checks are unverified and the PR remains draft. |
| #25 | `d6561c1` | 0 | 0 | Lane B; source/legal verification and independent review remain outstanding. |

For PR #19, the changed-file listing confirms only:
- `docs/privacy/data-governance-architecture.md`
- `docs/privacy/privacy-impact-assessment-template.md`

Both files are still present on `main`, confirming that the corrective PR has not yet been merged. Its current PR diff is deletion-only for those two documents. No merge was performed because the required automated validation is unavailable/unverified and the PR remains draft. A documented author self-review may be added, but it cannot be recorded as an independent approval.

The other 21 PRs were not individually re-queried for reviews or workflow runs in this refresh. Their prior matrix entries remain the last full review snapshot and must not be interpreted as a new per-PR validation result.

## 10. Dependency and backlog triage

The active stack is sequential, not 24 independent merge candidates:

`#1 → #2 → #4 → #5 → #6 → #7 → #8 → #9 → #10 → #11 → #12 → #13 → #14 → #15 → #16 → #17 → #18 → #20 → #21 → #22 → #23 → #24 → #25`

PR #19 is a separate corrective branch targeting `main`; it is not part of that feature stack.

Operational consequence:
- Do not merge a child PR while its base is still an unmerged feature branch.
- Avoid rebasing the whole stack or retargeting child PRs en masse; that would change review scope and create avoidable conflict risk.
- The fastest safe route is to secure the appropriate independent/domain reviewers for the Lane B stack, validate the earliest base PR first, then advance in dependency order.
- PR #19 can be handled separately once its Lane A self-review and applicable checks are recorded. Missing CI remains **unverified**, not a pass.
- No duplicate PRs were identified from the current list; no PRs were closed or merged during this refresh.

**Current blocker requiring human input:** at least one independent GitHub username or team for governance review, plus qualified domain reviewers for legal/electoral, privacy, finance, and security matters as relevant. Do not invent reviewer identities or count the author as independent.


## 11. Project-owner direction — review deferral, 23 December 2026

The project owner has explicitly reiterated that **all reviews are deferred**. Reviewer nomination and reviewer availability are therefore not current execution dependencies. Do not repeatedly request a governance reviewer for PR #1 or treat the absence of a named reviewer as a reason to stop authorized documentation, research, repository hygiene, or safe technical validation work.

This is a scheduling/status direction, not a claim that reviews have occurred:
- Formal review counts remain whatever GitHub records; this direction creates no review submission or approval.
- Independent and domain review may be scheduled for a later project phase; until then, affected materials remain proposals/research, not adopted policy, legal advice, or operational authorization.
- The project may continue with source traceability, official-source research, synthetic-only tests, documentation consistency, accessibility, and read-only automation.
- Do not merge PRs, bypass repository controls, publish/activate workflows, or undertake legal, financial, privacy-sensitive, electoral, or other real-world actions merely because reviews are deferred. Those actions retain their separate authorization and safety gates.
- Record review state as **deferred by project direction**, separately from **not reviewed**, **review requested**, **approved**, and **rejected**.

The earlier statement in §10 that a named independent reviewer is a current blocker is superseded by this direction. No reviewer identity is required to continue the currently authorized work.


## 12. Live reconciliation — 26 December 2026, 18:50 Pacific

This section supersedes the open-stack counts, dependency status, and PR #19/mainline statements in §§4–10 above. Earlier sections are retained as historical snapshots.

### Actual merge destinations

A fresh GitHub API review of all PRs #1, #2, and #4–#25 shows 24 PRs closed as merged. **Those 24 merges did not all land on `main`:**

- PR #1 merged the founding blueprint into `main`.
- PR #19 separately merged the corrective removal of the two accidentally added privacy architecture/PIA files into `main`.
- PR #2 and downstream PRs #4–#18 and #20–#25 were merged into their immediate feature-branch bases in the sequential stack. They did not automatically propagate to `main`.

The current `main` head is `a20435de14b1def954eb6f3f77ece87ba59aed0a4fd00b53f246ef6a4e0b7a12`. Its tree contains the founding blueprint and the PR #19 corrective state, but not the downstream jurisdiction research, FSA profile/schema/validator/tests, expanded governance and policy package, privacy architecture/PIA, release gates, or source-traceability register.

The final downstream stack was retained on `docs/review-release-gates-2026-12-21`. A draft integration PR was opened to expose that stack against `main`:

- **PR #26:** [Integrate NDGLSP founding documentation stack into main](https://github.com/Interested-Deving-1896/New-Democratic-Green-Liberal-Socialist-Party_NDGLSP/pull/26)
- Base: `main`; head: `docs/review-release-gates-2026-12-21`.
- Current head: `d73fb062d72ee9ab91eddf1356691182445a399e4d645cbb451b4701b92429c4`.
- The integration branch was synchronized with the current main commit by a non-forced two-parent merge commit, preserving the feature-stack tree and adding main to its ancestry.
- GitHub reports PR #26 as `clean` / mergeable, with 52 changed files, 5,060 additions, and 86 deletions. It remains open, draft, and unmerged.

### Reviews and validation

The project-owner direction to defer all reviews remains in force. No formal approval is claimed. Targeted current review-history checks for PRs #1, #19, and #25 each returned zero formal reviews; the historical stack-wide zero-review snapshot remains a previous observation, not a substitute for re-querying every merged PR.

GitHub Actions workflow run [#52040737215](https://github.com/Interested-Deving-1896/New-Democratic-Green-Liberal-Socialist-Party_NDGLSP/actions/runs/52040737215) completed successfully against PR #26 head `d25c1b3`. The subsequent current head `d73fb06` changes only this review-metrics document; the profile, schema, validator, workflow, and test files are unchanged from the successful run. All job steps passed, including source archive download, Python setup, dependency installation, profile validation, and regression tests. Five profile regression tests also passed locally, including a negative test confirming malformed workstream collections return validation errors rather than crashing. These checks validate only the machine-readable project profile and its tests; they do not validate legal conclusions or policy/privacy adequacy.

PR #19's corrective deletion is on `main`; its two target files are absent from the current main tree. The downstream PR #20 privacy architecture and PIA documents are present on the integration branch and are proposed through PR #26.

### Current operational interpretation

- Open PRs: one draft integration PR (#26).
- Closed/merged historical PRs: 24 (#1, #2, #4–#25).
- The downstream stack is proposed for integration, not yet part of `main`.
- Mergeability is not review, approval, legal validation, or adoption.
- All legal, governance, policy, privacy, finance, registration, and launch materials remain drafts/research pending qualified human review and the required member decisions.
- No personal-data intake, fundraising, fund flows, fiscal hosting, registration, statutory filing, candidate endorsement, election/campaign activity, public launch, production activation, or workflow dispatch is authorized by this snapshot.

**Status:** PR #26 is the single mainline integration proposal. Do not merge it solely because GitHub reports it cleanly mergeable or because the project-owner has deferred reviews.


## 13. Live reconciliation — 27 December 2026

- Current PR #26 head: `b6363012653c13a09d38efd10d951b29ce9140506586f1b88cbd14b439cb8f81`; base `main` at `a20435de14b1def954eb6f3f77ece87ba59aed0a4fd00b53f246ef6a4e0b7a12`.
- PR #26 remains open, draft, and unmerged. GitHub's latest API response reports `mergeable=true`; this is not review, approval, or authorization to merge.
- PR currently contains 52 changed files, 5,129 additions, and 86 deletions. Compared with the previously recorded head `e8379459166a137412cd6c2367ebb669605248706a6b53a8ca672ac41e453f65`, exactly three commits were added and exactly three existing research documents changed: the New Brunswick Bill 18 note, the Canadian jurisdiction matrix, and the validation register. The delta is documentation-only (69 additions, no deletions); no profile/schema/validator/workflow/test files changed.
- A fresh GitHub Actions run, [#52040832761](https://github.com/Interested-Deving-1896/New-Democratic-Green-Liberal-Socialist-Party_NDGLSP/actions/runs/52040832761), completed successfully against the prior documentation head `e8379459166a137412cd6c2367ebb669605248706a6b53a8ca672ac41e453f65`. All job steps passed: source archive download, Python setup, dependency installation, profile validation, and regression tests. The current documentation-only commits do not match the workflow's path filters, so no new run was triggered for `b636301...`. This is recorded rather than claiming CI ran on the current head.
- The 27 December source refresh adds live official-source reconciliation for Alberta, New Brunswick, PEI, Newfoundland and Labrador, Yukon, NWT, Nunavut, and Nova Scotia. Bill 18's 11 December Royal Assent is confirmed by the Legislative Assembly status page; the $50 annual increase begins 1 January 2027, not before. Remaining statutory-currentness and commencement questions are explicitly retained.
- Review deferral remains in force. No formal review or approval is claimed. No merge, registration, statutory filing, personal-data collection, fundraising, fund transfer, endorsement, campaign activity, public launch, production activation, or workflow dispatch was performed.

**Status:** the latest changes are three documentation-only commits on the existing integration branch. PR #26 remains a draft proposal to integrate the accumulated stack into `main`; do not merge it solely because GitHub reports it mergeable or CI passed on the prior code/documentation head.


## 14. Latest head correction — 27 December 2026

This section supersedes the point-in-time head/count in section 13 after the metrics document itself was committed.

- Latest PR #26 head at this snapshot: `302018a7b75493bc161faf642b8e65bc41c31934f07b1fadc8a507bbacf60d72`; base remains `main` at `a20435de14b1def954eb6f3f77ece87ba59aed0a4fd00b53f246ef6a4e0b7a12`.
- PR #26 remains open, draft, and unmerged. GitHub reports `mergeable=true`; no formal reviews are recorded.
- PR totals: 52 changed files, 5,141 additions, 86 deletions.
- Compared with head `e8379459166a137412cd6c2367ebb669605248706a6b53a8ca672ac41e453f65`, there are four commits and four documentation files changed: the New Brunswick Bill 18 research note, Canadian jurisdiction comparison matrix, validation register, and this metrics document. The net diff for those four files is 81 additions and no deletions. No profile/schema/validator/workflow/test files changed in this four-commit delta.
- GitHub Actions run [#52160850849](https://github.com/Interested-Deving-1896/New-Democratic-Green-Liberal-Socialist-Party_NDGLSP/actions/runs/52160850849) was observed queued against head `302018a...` at the time of this snapshot. Its eventual conclusion must be checked separately; no success is claimed here.
- Earlier successful run [#52040832761](https://github.com/Interested-Deving-1896/New-Democratic-Green-Liberal-Socialist-Party_NDGLSP/actions/runs/52040832761) remains the latest completed success known at the prior snapshot and tested head `e837945...`.
- All reviews remain deferred by project-owner direction. No review/approval, merge, legal or policy adoption, registration, filing, personal-data collection, fundraising, finance operation, endorsement, campaign activity, public launch, production activation, or workflow dispatch was performed.

**Status:** section 13 is retained as a historical snapshot; this section records the subsequent four-commit documentation-only state. PR #26 remains a draft integration proposal and is not to be merged without separate authorization and applicable human/legal gates.


## 15. Workflow completion update — 27 December 2026

- Workflow run [#52160850849](https://github.com/Interested-Deving-1896/New-Democratic-Green-Liberal-Socialist-Party_NDGLSP/actions/runs/52160850849) completed with conclusion `success` against commit `302018a7b75493bc161faf642b8e65bc41c31934f07b1fadc8a507bbacf60d72`.
- All steps passed: job setup, exact source archive download, Python setup, dependency installation, project-profile validation, and regression tests.
- The current PR head at this update is `2bf54d58fac63b647903f39f6d0a570af5b4f41a7bb009a703135e4d013cc640`; the only commit after the tested `302018a...` head changes this metrics document. Profile, schema, validator, workflow and test code are unchanged, but this is not represented as a workflow run on the current documentation head.
- PR #26 remains open, draft, unmerged, and with review deferral in force. CI success does not establish legal validity, human approval, policy adoption, or operational readiness.
