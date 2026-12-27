# NDGLSP staged readiness gates

> **Purpose:** prevent draft materials, software automation, or informal decisions from being mistaken for legal registration, member authorization, or operational readiness.

## Gate 0 — repository and source integrity

Required:
- Preserve the supplied Gemini discussion as the originating proposal.
- Maintain source-to-document traceability and a decision register.
- Mark proposals, research findings, inferences, and human decisions separately.
- Run schema, document, and workflow validation.
- Keep personal data, credentials, and financial records out of Git.

Exit evidence: reviewed documentation and passing automated tests. This gate does not authorize public operations.

## Gate 1 — founding-group deliberation

Required:
- Confirm the proposed name, principles, scope, and initial priorities through a documented human process.
- Decide whether the seven-level model is retained, revised, or treated as an organizing taxonomy only.
- Deliberate membership categories, voting rights, branch recognition, leadership, terms, conflicts, discipline, appeals, and dissolution.
- Record dissent, unresolved questions, and decision authority.

Exit evidence: approved founding resolutions and a constitution/bylaws draft ready for qualified review.

## Gate 2 — legal-entity and electoral-pathway review

Required:
- Select the initial jurisdiction and exact legal form.
- Verify current official requirements for registration, names, responsible officers, membership/elector declarations, financial accounts, contributions, expenses, reporting, and audits.
- Determine whether a federal, provincial/territorial, local, or non-electoral association is appropriate.
- Obtain qualified legal advice on entity structure, affiliation, liability, tax, and electoral finance.

Exit evidence: written jurisdiction-specific compliance matrix and human approval. No filing is made by this gate.

## Gate 3 — privacy and information governance

Required:
- Identify each entity's privacy responsibilities and service providers.
- Complete a privacy impact assessment and threat model.
- Approve collection purposes, notices, consent, access, correction, retention, deletion, breach response, and complaint processes.
- Select a secure membership system only after review; use synthetic test data before approval.
- Confirm any cross-branch data sharing and international processing.

Exit evidence: approved privacy program and system assessment. Draft forms must not be used before this gate.

## Gate 4 — finance and platform controls

Required:
- Identify legally responsible financial officers and distinct legal entities.
- Approve budgets, accounting controls, bank mandates, dual authorization, expense evidence, reconciliation, and audit arrangements.
- Assess Open Collective or another tool only for a clearly defined non-election use case.
- Confirm platform terms, fiscal-host role, fees, tax/accounting treatment, privacy, security, and Canadian availability.
- Keep regulated electoral funds and non-election community funds segregated.

Exit evidence: written finance-control approval and, if applicable, a non-production synthetic-data test. No live account or payment integration is created by repository automation.

## Gate 5 — policy and public communications readiness

Required:
- Review policy proposals for jurisdiction, evidence, cost, trade-offs, implementation, rights, environment, labour, and distributional effects.
- Distinguish adopted policy from draft proposals.
- Approve accessibility, plain-language, localization, correction, and records policies.
- Confirm public descriptions do not imply registration or official status that has not been obtained.

Exit evidence: human-approved public materials and documented publication authority.

## Gate 6 — limited operational pilot

Only after Gates 1–5:
- Confirm the exact local jurisdiction and lawful operating model.
- Approve named responsible people and their roles.
- Authorize any specific data collection, public account, contract, or expenditure separately.
- Conduct a tabletop exercise for privacy incident, financial error, complaint, and governance dispute.
- Publish a pilot scope, safeguards, review date, and stop conditions.

Exit evidence: explicit written authorization by the legally competent human decision-makers and any required regulator-facing registration completed independently.

## Gate 7 — expansion and election readiness

Expansion requires a fresh review for each jurisdiction. Election readiness additionally requires confirmation of registration status, candidate eligibility, endorsement rules, financial agent, campaign account, contribution controls, expense controls, filing calendar, and audit arrangements.

## Automation boundary

Automated systems may validate documents, test schemas, produce read-only plans, and report evidence. They must not autonomously:
- Register the party or an elector organization.
- Appoint statutory officers or sign declarations.
- Collect or export member, elector, or donor personal information.
- Open financial accounts, accept contributions, or disburse funds.
- Endorse candidates or initiate campaign activity.
- File statutory returns, sign legal documents, or represent a draft as approved.
- Merge or deploy changes without the separately required human authorization.
