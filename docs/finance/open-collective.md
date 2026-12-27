# Open Collective and financial transparency architecture

## Purpose

The Gemini discussion proposes incorporating Open Collective (https://opencollective.com/) and its open-source ecosystem (https://github.com/opencollective) into NDGLSP's democratic transparency and community-building infrastructure.

The design goal is open-book budgeting for non-election activity, community project support, and transparent expense accountability—without confusing those functions with regulated political contributions or campaign expenses.

## Proposed uses

- **Democratic bedrock:** public budgets, approved expenses, invoices/receipts where safe to disclose, and periodic financial summaries.
- **Eco/health projects:** separately tracked community projects such as watershed restoration, community gardens, and climate-resilience work.
- **Public digital infrastructure:** evaluate Open Collective's hosted service and open-source components; document hosting, maintenance, security, licensing, and accessibility before selecting a deployment model.
- **Community ecosystem:** support independent non-election community initiatives only where the fiscal-hosting arrangement, governance, tax treatment, liability, and legal status are understood.

## Mandatory finance separation

Create a hard operational boundary between:
1. **Non-election community/organizational funds**, which may be suitable for an approved Open Collective workflow after legal, tax, accounting, and platform review; and
2. **Regulated electoral funds**, which must be handled through the accounts, responsible officers, contribution intake, expense controls, and disclosure processes required by the applicable electoral law.

Do not use an Open Collective account, fiscal host, payment processor, or public ledger as the collection or disbursement route for regulated campaign funds unless the relevant regulator and qualified counsel confirm the specific arrangement is lawful in writing.

A public transparency page should not be treated as a substitute for statutory books, bank records, filings, or auditor access.

## Privacy and publication

- Publish budgets and aggregate transaction data by default.
- Redact personal addresses, signatures, payment details, sensitive project information, and unnecessary identifying information.
- Do not promise that a contribution is anonymous until the payment provider, fiscal host, accounting system, and applicable disclosure laws have been reviewed.
- Obtain specific consent before optional public recognition of a person.
- Preserve legally required private records separately with strict access controls.
- Never mirror raw bank statements or donor/member records into a public system.

## Technical evaluation checklist

Before deployment, assess:
- Hosted vs self-hosted product scope and current maintenance status.
- Supported currencies, payment processors, fees, payout rules, and country availability.
- Fiscal-host legal relationship and liability.
- User roles, approvals, audit trail, exports, and reconciliation.
- Privacy terms, data residency, subprocessors, retention, and deletion.
- Accessibility, localization, security updates, backups, and incident response.
- Licensing and obligations for any self-hosted or modified software.

## Suggested staged rollout

1. Research the current Open Collective product and repository architecture.
2. Run a non-production demonstration with synthetic data only.
3. Define approval limits, dual controls, expense evidence, and reconciliation.
4. Obtain accounting, tax, privacy, and legal review.
5. Pilot only a non-election community project after approval.
6. Audit the pilot and publish a lessons-learned report.

## Explicit non-goals

- No campaign contribution processing.
- No campaign expense disbursement.
- No donor/member list publication.
- No public mirroring of raw bank statements.
- No claim that the platform itself establishes statutory compliance.
