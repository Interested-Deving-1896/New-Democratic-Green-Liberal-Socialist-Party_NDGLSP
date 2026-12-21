# Project Review and Release Gates

**Status:** Working governance document. This document does not adopt party policy, establish a legal entity, authorize regulated political activity, or replace qualified legal advice.

## 1. Purpose

This register makes the NDGLSP repository's review and release sequence explicit. It separates drafting, factual research, technical validation, independent review, member decisions, and legally regulated actions so that progress in one area is not mistaken for approval in another.

## 2. Evidence and decision labels

Every substantive item should be labelled using one of these states:

- **Source-derived proposal** — language or concepts present in the founding discussion; not automatically adopted.
- **Research finding** — a claim supported by a dated source, preferably an official primary source, with jurisdiction and scope recorded.
- **Working design** — a proposed implementation or governance mechanism awaiting review.
- **Validated technical artifact** — tests or checks passed for a specific commit; this does not validate legal or policy content.
- **Independent review pending** — review by someone who did not author the work has not yet occurred.
- **Member decision pending** — only the organization's properly authorized human process can adopt or ratify the item.
- **Legally gated** — requires current jurisdiction-specific legal/regulatory confirmation and, where appropriate, qualified professional advice.
- **Approved for a defined use** — approval must name the approving authority, scope, date, and limits. Never infer approval from a merged pull request.

Do not use “approved,” “compliant,” “registered,” “launched,” or “production-ready” without evidence identifying the authority and exact scope.

## 3. Pull-request integration order

The repository uses a stacked sequence. Review each change against its declared base and verify the exact head commit before integration.

1. **PR #19 — main-branch correction:** review and resolve the unintended privacy-document additions on `main`. Do not treat the revert as complete until it is independently reviewed and merged.
2. **PRs #1–#2 — foundation and project integration:** establish the founding blueprint and project manifest/roadmap.
3. **PRs #4–#18 — jurisdiction research:** review each jurisdictional paper for current official sources, dates, legal scope, and explicit uncertainty; then review the Canada-wide comparison.
4. **PR #20 — privacy/data governance:** review purpose limitation, data minimization, privacy impact assessment, retention, access, transfer, and entity-specific legal analysis.
5. **PR #21 — policy development:** review the four-layer policy process, evidence requirements, jurisdictional authority, costing, impacts, and trade-offs.
6. **PR #22 — constitution and internal governance:** review decision rights, membership categories, quorum, voting, conflicts, appeals, and unratified thresholds.
7. **PR #23 — digital privacy controls:** verify that implementation remains disabled by default, uses synthetic-only acceptance scenarios, and cannot be mistaken for permission to collect or process personal information.

This list is a sequencing guide, not a statement that any pull request has passed review. Where the GitHub base/head graph differs, resolve the graph before merging.

## 4. Required review gates

| Gate | Required evidence | Must not be inferred |
|---|---|---|
| Source fidelity | Traceable source references and explicit gaps | That a proposal is adopted |
| Legal and electoral research | Current official source, jurisdiction, date checked, scope, uncertainty | That a general Canadian rule applies everywhere |
| Privacy | Entity-specific purpose and legal-basis analysis, PIA, retention and access controls | Permission to collect personal data |
| Finance | Regulator-specific rules, accounting separation, qualified review | Permission to solicit, accept, transfer, or spend funds |
| Governance | Independent review and a properly authorized human/member decision | Ratification by document publication or PR merge |
| Technical | Reproducible checks tied to exact commit SHA | Legal compliance, security assurance, or operational readiness |
| Launch | All prior gates, named accountable humans, written approvals, and jurisdiction-specific readiness evidence | Automatic authority to register, campaign, endorse, fundraise, or launch |

## 5. Data and automation boundary

- Use synthetic fixtures only in repository content, CI, examples, and acceptance scenarios.
- Do not place membership, elector, donor, volunteer, candidate, or other personal records in Git, issues, pull requests, logs, artifacts, or test fixtures.
- Do not build or activate intake, identity, consent, payment, donor, membership, voter, or campaign workflows as part of documentation validation.
- Automation may check document structure, schemas, links, and reproducible non-sensitive tests. It must not make legal, policy, membership, endorsement, financial, or electoral decisions.
- Keep non-election community-project funds separate from regulated political contributions and expenses; do not use a crowdfunding or fiscal-hosting service for campaign activity without regulator confirmation and qualified advice.

## 6. Decision register template

Record decisions in a separate, reviewable entry with:

- Decision ID and concise subject
- State label from section 2
- Source or evidence references, including publication/check dates
- Jurisdiction and affected entity
- Options considered and material trade-offs
- Privacy, accessibility, environmental, labour, fiscal, and distributional impacts where relevant
- Independent reviewer and review date
- Authorized decision-making body, quorum/process, and decision date
- Scope, conditions, expiry/review date, and reversal process

Do not record personal or sensitive member details in this public repository. Use aggregate or synthetic examples only.

## 7. Current blockers and hand-off

- Independent reviewers have not yet been identified/requested for the open draft stack. A contributor must not approve their own work as independent review.
- The repository owner is also the author of the current work; their username is not an independent reviewer for their own changes.
- Legal and electoral claims require current official-source verification and jurisdiction-specific review before reliance.
- Proposed membership ages, voting thresholds, petition thresholds, committee powers, and organizing tiers remain proposals until properly deliberated and ratified.
- No merge, registration, incorporation, fundraising, regulated political contribution, candidate endorsement, campaign activity, public launch, or production activation is authorized by this document.

## 8. Review cadence

Before each merge, confirm: (1) exact PR base and head; (2) changed-file scope; (3) current CI result for the exact head SHA; (4) independent review; (5) unresolved legal/privacy/finance flags; and (6) that the merge is within explicit authorization. Re-check after rebases or new commits.