# Digital privacy implementation specification

Status: proposed design only. All live processing is disabled by default. This is not legal approval, an operational system, or authorization to collect data.

## Boundaries

Maintain separate controllers and purpose-scoped stores for membership, statutory declarations, finance, campaigns and non-election community projects. No national data lake or automatic cross-entity access. Indigenous governments and rights-holders are not party branches. GitHub, CI, logs and public ledgers must never contain real personal data. Use synthetic fixtures only.

## Activation gate

Each purpose requires an identified legal entity, jurisdiction, owner, legal basis, notice, minimum fields, recipients, retention schedule, privacy impact assessment, legal and privacy approval, access review and documented human activation. Unknown or missing evidence means deny. Approval is scoped to one purpose and entity; changes require reassessment. No agent may approve purposes or activate collection.

## Logical components

- Identity service: separate staff and participant identities; MFA for privileged and restricted access; role and entity scoped permissions; revoke access on role termination.
- Purpose registry: versioned purpose, legal basis, notice version, allowed fields, access roles, expiry and approval references. No personal records in the registry repository.
- Consent and notice: distinguish optional communications, membership, statutory declarations and finance. Record notice and consent where applicable in the restricted operational system, with withdrawal and correction routes.
- Access enforcement: deny by default; require entity, purpose, role and record scope. Separate administrator, approver, finance operator and auditor duties.
- Retention: schedule per entity and record class; legal holds override deletion only with documented authority; verify deletion including backup expiry and processor copies.
- Audit: restricted, tamper-evident records of access, changes, exports, approvals and revocation. Avoid sensitive payloads; set separate access and retention.
- Transfer: require recipient, processor terms, jurisdiction assessment, minimum fields and onward-transfer restrictions. No default cross-branch access.
- Incident handling: contain access, preserve restricted evidence, notify privacy lead, assess legal notification duties, document remediation and review. Never post incident details in GitHub.

## Release gates

Before any live use, obtain qualified jurisdiction-specific review, vendor and processor assessment, privacy impact assessment, threat and access review, tested backup restoration and revocation, incident exercise, retention/deletion verification, and explicit human authorization. No production credentials or live data in development.

## Synthetic acceptance scenarios

1. Missing or expired purpose approval denies collection.
2. A local role cannot read another entity's records without approved transfer.
3. Membership does not establish elector or contributor eligibility.
4. A finance operator cannot independently approve and audit the same transaction.
5. An optional communications withdrawal stops future communications without erasing legally required records.
6. A legal hold prevents scheduled deletion until authorized release.
7. Exports require authorization and create restricted audit events.
8. AI agents cannot activate processing, decide eligibility or disclose records.
9. Public outputs exclude personal information and restricted fields.
10. An incident exercise routes to the accountable privacy lead without exposing personal data in development systems.

## Decision and evidence record

For each gate record the accountable human role, scope, evidence reference, decision, expiry and review date in the appropriate restricted system. Repository documentation may contain only non-identifying status and synthetic examples. All gates remain unapproved until separately verified.
