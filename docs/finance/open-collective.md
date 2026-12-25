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


## Current product-structure findings (checked 2026-12-17)

The official Open Collective materials clarify several architectural points that should shape any future evaluation:

- **Open Collective is the software platform and public financial ledger; it is not itself the bank account or legal/financial home for a Collective.** A fiscal host is the separate legal organization that holds funds, administers payments, and assumes financial, accounting, tax, and compliance responsibilities. See the [Open Collective fiscal-host documentation](https://documentation.opencollective.com/fiscal-hosts/fiscal-hosts) and [Open Collective's fiscal-hosting overview](https://opencollective.com/fiscal-hosting).
- A Collective that receives or pays out money needs an eligible fiscal host, unless it is operating through an appropriately constituted independent organization with the required financial accounts and payment arrangements. Host eligibility, geography, mission restrictions, fees, and terms vary; do not assume a host will accept a political party or an affiliated activity.
- **Open Source Collective is a distinct US nonprofit fiscal host**, not simply another name for the Open Collective platform. Its published mission is focused on open-source projects and adjacent communities. Do not assume it is an eligible host for NDGLSP party, electoral, or general civic activities.
- The GitHub repository at https://github.com/opencollective/opencollective describes itself as the issue/RFC tracker and says the product's code is split across separate repositories (including API, frontend, PDF, REST, and image services). It is not a single self-hostable application repository. A self-hosting proposal therefore requires a separate architecture, licensing, dependency, deployment, security, and maintenance assessment for the relevant codebases.

### NDGLSP decision

The current recommended scope is **evaluate Open Collective as a possible non-election community-project ledger only**. Do not create an NDGLSP Collective, apply to a fiscal host, connect payment processors, or accept funds as part of this repository work. First obtain a written view from a qualified Canadian accountant and lawyer on whether the proposed activity, entity, fiscal-host relationship, and platform arrangement are permissible and how they must be accounted for and disclosed.

### Product references

- Platform: https://opencollective.com/
- Official documentation: https://documentation.opencollective.com/
- Fiscal-host model: https://documentation.opencollective.com/fiscal-hosts/fiscal-hosts
- Platform overview / issue tracker: https://github.com/opencollective/opencollective
- Open Source Collective's separate fiscal-host information: https://oscollective.org/
