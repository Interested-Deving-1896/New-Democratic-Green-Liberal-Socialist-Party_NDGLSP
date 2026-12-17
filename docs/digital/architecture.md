# NDGLSP digital architecture — design draft

> No member database, donation workflow, campaign system, or public portal is deployed or authorized by this design.

## 1. Public information layer

The public website and repository should publish:
- Founding principles and clearly labelled draft status.
- Constitution, policy proposals, meeting decisions, and annual reports once approved for publication.
- Jurisdiction-specific legal status with source and checked date.
- Accessible contact and correction channels.
- Privacy notice and records explaining what information is not collected.

Public pages must not expose member lists, donor identities, private contact details, signatures, account information, or raw statutory records.

## 2. Governance and proposal layer

A future proposal system may support:
- Policy proposal submission and version history.
- Four-layer committee review.
- Consultation summaries and recorded decisions.
- Meeting agendas, minutes, and voting records.
- Accessibility and localization workflows.

Before implementation, define the authoritative record, identity/eligibility model, appeals, audit logs, retention, and public/private visibility for every data type.

## 3. Membership information boundary

Do not store member or elector personal information in this Git repository or its issues. Any future membership system requires:
- Legal entity and privacy-controller analysis.
- Privacy impact assessment and threat model.
- Data minimization and purpose limitation.
- Encryption, MFA, role-based access, audit logging, backups, and incident response.
- Retention and deletion rules, including statutory exceptions.
- Synthetic data for development and testing.

A single sign-on identity must not automatically merge legally distinct statutory registers or confer voting rights across jurisdictions.

## 4. Finance information boundary

Keep accounting source records and regulated campaign records in their legally required systems with access restricted to authorized financial officers. Public transparency should use reviewed aggregate exports or redacted records, not raw bank statements.

Open Collective is a candidate for non-election community-project transparency only after platform, fiscal-host, accounting, tax, privacy, and legal review. It is not a default payment processor for party or campaign funds.

## 5. Security baseline

- Require MFA for maintainers and privileged accounts.
- Use least-privilege repository and service permissions.
- Store no secrets, tokens, payment data, or personal registers in Git.
- Require reviewed changes, protected default branches, and passing CI.
- Maintain dependency scanning, secret scanning, backups, and incident procedures.
- Publish a vulnerability-reporting route.
- Test recovery and access revocation periodically.

## 6. Accessibility and resilience

Plan for WCAG-aligned accessibility, mobile-friendly design, low-bandwidth access, plain language, multilingual content, and non-digital participation routes. Define hosting ownership, data export, backups, continuity, and vendor exit plans before selecting a service.
