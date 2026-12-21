# NDGLSP privacy and data-governance architecture

**Status:** Proposed control architecture; not adopted, not a published privacy policy, and not authorization to collect or process personal information.  
**Research snapshot:** 20 December 2026  
**Related documents:** `docs/privacy/pipa-policy-draft.md`, `docs/privacy/privacy-impact-assessment-template.md`, jurisdiction research notes, and the Canada-wide comparison matrix.

## 1. Purpose and governing principles

This architecture defines the minimum controls required before NDGLSP or any affiliated entity collects, stores, uses, discloses, or destroys personal information. It is designed for a federated political organization whose legal status and privacy obligations vary by entity, activity, and jurisdiction.

Principles:

1. **Purpose limitation:** collect information only for a defined, lawful, disclosed purpose.
2. **Data minimization:** collect the least amount of information necessary, for the shortest justified period.
3. **Entity and jurisdiction separation:** do not assume one party branch, privacy officer, policy, consent, or legal basis covers every affiliate or activity.
4. **No default central data lake:** do not aggregate all members, electors, donors, volunteers, candidates, and community beneficiaries into one unrestricted database.
5. **Security by default:** least privilege, strong authentication, encryption, audit logging, secure backups, and incident response.
6. **Transparency:** explain collection, statutory/public disclosure, use, sharing, retention, and complaint channels before collection.
7. **No political profiling:** do not infer or generate sensitive political, ideological, health, religious, racial, or other sensitive attributes from unrelated data.
8. **Human accountability:** no autonomous agent may approve a purpose, expand access, disclose personal data, make eligibility decisions, or initiate collection.

## 2. Legal scope is entity- and activity-specific

There is no single national privacy rule that can safely be applied to every NDGLSP activity.

- The federal *Canada Elections Act* ss. 446.2–446.7 establish party-specific privacy requirements in defined federal electoral contexts. The rules do not automatically govern every provincial branch, local elector organization, municipal party, candidate, non-election community project, or informal chapter.
- Section 446.4's relationship with provincial/territorial privacy law is scoped; do not treat it as a blanket displacement for all party activity.
- BC PIPA and OIPC guidance require entity/activity-specific analysis, including the interaction with the 2026 federal amendments.
- Québec's authorization process creates public-record consequences for party application/support-slip information held by Élections Québec. The party's own private-sector privacy obligations require separate legal analysis.
- Other provinces and territories require separate review of applicable private-sector, public-sector, electoral, tax, and financial-record laws.
- PIPEDA, provincial private-sector statutes, public-sector statutes, and electoral statutes must not be assumed to apply or not apply without legal analysis.

**Required rule:** before a system or activity is enabled, identify the legal entity/controller, jurisdiction, activity, applicable law, legal authority/consent basis, statutory disclosure rules, and responsible privacy officer/lead. Record the analysis in a jurisdiction-specific privacy register.

## 3. Data classification

| Class | Examples | Default handling |
|---|---|---|
| Public | Approved platform, adopted policies, published meeting notices, aggregate non-identifying statistics, legally public filings | May be published after approval and disclosure review. |
| Internal | Draft minutes, internal work plans, non-sensitive committee records, aggregate membership counts | Access limited to authorized party personnel; not automatically public. |
| Confidential | Member contact details, volunteer availability, internal correspondence, non-public complaints, internal ballot administration records | Need-to-know access, encryption, logging, defined retention, no public repository. |
| Restricted | Petition/support signatures, elector lists, contributor/donor records, payment/bank details, identity documents, authentication data, privacy incidents, legal advice, sensitive political opinions or inferred profiles | Separate secure systems; explicit legal authority and access approval; no GitHub, public trackers, public ledgers, or general-purpose AI ingestion. |

Classification is based on the most sensitive field in a record. A record containing both public and restricted fields is treated as restricted until a safe redacted copy is created.

## 4. Data-subject and record categories

A data inventory must separately identify:

- internal party members and applicants;
- statutory elector/petition/support-slip signatories;
- contributors, donors, and membership-fee payers;
- volunteers, employees, contractors, and office-holders;
- candidates, campaign staff, and official/financial agents;
- community-project participants, service users, beneficiaries, and partner organizations;
- Indigenous governments, rights-holders, and community representatives;
- complainants, witnesses, and persons involved in safeguarding or integrity processes.

These categories are not interchangeable. In particular:

- internal membership does not prove statutory elector status;
- a member list is not an elector register;
- an elector register is not a general-purpose party CRM;
- contributor eligibility is not the same as membership eligibility;
- community-project participants are not automatically party supporters or members;
- a person's public statement or attendance must not be converted into a political-affiliation record without a lawful, disclosed purpose.

## 5. Purpose registry and collection gate

Every proposed collection must have a documented purpose record with:

- accountable legal entity and jurisdiction;
- specific purpose and operational owner;
- applicable law and legal authority or consent basis;
- data fields and source;
- data-subject categories;
- mandatory vs optional fields;
- collection notice and retention criteria;
- permitted uses, recipients, processors, and disclosures;
- access roles and safeguards;
- statutory/public disclosure consequences;
- access/correction/complaint process;
- deletion or anonymization trigger;
- approval record and review date.

No collection may start until the Privacy Officer/lead and legal reviewer approve the purpose record. If legal authority or applicable law is uncertain, the default is **do not collect**.

Optional communications, newsletter subscriptions, public recognition, photography, event registration, volunteering, internal membership, statutory support signatures, and regulated contribution records must be treated as distinct purposes. Do not bundle consent.

## 6. Special controls for electoral registers and statutory support

### Elector lists

- Obtain an elector list only where the relevant statute and election authority permit the entity and purpose.
- Record the legal basis, recipient, permitted uses, expiry, onward-sharing restrictions, and deletion date.
- Do not copy an elector list into the membership system, general CRM, analytics warehouse, public repository, or Open Collective.
- Do not enrich elector data with consumer, location, inferred political, health, or demographic profiles.
- Keep any legally required campaign copy in a segregated system with access limited to authorized campaign roles.

### Petitions and party-authorization support slips

- Do not collect signatures until the relevant election authority confirms the current form, eligible-elector test, collection method, minimum/validity rules, and disclosure consequences.
- Explain whether names, addresses, signatures, membership-card details, or declarations may become public.
- Use an approved, restricted collection channel; do not send raw forms by email or upload them to GitHub.
- Maintain chain-of-custody, validation logs, and destruction/retention controls.
- Québec's provincial authorization support slips are especially sensitive because the 2026 Élections Québec guide states that application/support-slip information becomes public after authorization, except telephone numbers and email addresses. Confirm the annual member list's access status separately.

## 7. Membership, age, and youth safeguards

The founding discussion proposes internal membership from age 14. This is a proposal, not an adopted or legally validated rule. Before any youth membership system is designed:

- obtain jurisdiction-specific legal review of capacity, consent, privacy, safeguarding, communications, fundraising, and statutory party membership requirements;
- separate youth internal participation from elector declarations, contributor eligibility, and candidate eligibility;
- do not collect full birth dates if a less intrusive age/eligibility attestation is sufficient;
- restrict access to youth records and prohibit public display of membership or contact details without a valid basis and specific approval;
- do not solicit contributions or statutory declarations from a person who is not legally eligible for that purpose.

## 8. Roles and separation of duties

Proposed governance roles (subject to statutory role requirements):

- **Accountable governing body:** approves purposes, policies, budgets, risk acceptance, and privacy appointments.
- **Privacy Officer / jurisdictional privacy lead:** oversees compliance, notices, access/correction requests, complaints, training, incident response, and privacy reviews. A statutory federal Privacy Officer must be separately appointed where required.
- **Data steward:** maintains the inventory, classification, access register, retention schedule, and processor register.
- **System administrator:** operates approved infrastructure but cannot approve new purposes or independently access restricted data without documented need.
- **Financial agent / chief agent / official agent:** maintains legally required contribution and expense records in the statutory finance system; access is segregated from general membership data.
- **Chapter/local custodian:** may access only records necessary for its lawful local function; no automatic national access.
- **Volunteer/committee member:** receives minimum role-based access for the task and loses it promptly when the role ends.

No one person should approve a purpose, administer access, process a financial transaction, and independently audit the same process.

## 9. Technical and organizational controls

Before any live personal information is stored:

- use a supported system with documented security, data location, subprocessor, export, deletion, backup, and incident terms;
- enforce MFA for all privileged and restricted-data accounts;
- use role-based access and least privilege, with periodic access reviews;
- encrypt data in transit and at rest; protect encryption keys separately;
- log access, changes, exports, administrative actions, and disclosures;
- use managed devices or equivalent controls for restricted data;
- separate production from development and testing;
- prohibit production-data exports into local developer machines or AI tools unless separately authorized and legally assessed;
- test backup restoration, account revocation, incident response, and secure deletion;
- review vendors, fiscal hosts, payment processors, and AI services before data transfer;
- use synthetic-only test fixtures and fake contributor/member/elector data.

### GitHub and public development boundary

This repository is public-facing project engineering/documentation. It must contain no real personal information, including:

- member, elector, donor, contributor, or volunteer names and addresses;
- signatures, elector declarations, membership-card numbers, birth dates, or identity documents;
- candidate or campaign financial records;
- payment/bank information, tax identifiers, credentials, or security incident details;
- private complaints, legal advice, or sensitive correspondence.

Do not put such information in source files, issues, pull requests, commits, test fixtures, workflow logs, artifacts, release assets, or public discussions. If accidentally disclosed, treat it as a privacy/security incident and follow the incident process; do not merely delete the visible copy and assume all cached/history copies are gone.

## 10. Data sharing and cross-jurisdiction transfers

There is no default permission for one branch to access another branch's personal data. Every transfer requires:

- sender and recipient legal-entity identification;
- purpose and legal authority;
- data fields and minimum necessary scope;
- jurisdiction and cross-border transfer assessment;
- processor/service-provider terms;
- access, retention, security, and onward-disclosure restrictions;
- public-disclosure and statutory-reporting assessment;
- documented approval and review/termination date.

Do not create a national data lake or shared donor/member database by default. A central index should contain only non-identifying metadata unless a legal/privacy assessment authorizes specific fields.

## 11. Financial and Open Collective data

- Statutory contribution records must be kept in the approved finance system and by the legally responsible officer.
- Public disclosure thresholds differ by jurisdiction; do not publish all donor identities simply because one jurisdiction requires public disclosure.
- A public ledger should contain approved budgets, aggregate totals, and redacted expense summaries, not raw bank statements, invoices with personal details, donor addresses, or member lists.
- Open Collective or another fiscal host must not be used for campaign funds unless the relevant regulator and qualified counsel confirm the specific arrangement in writing.
- Non-election community-project data and finances must be genuinely separate from party membership, donor, candidate, and campaign systems.

## 12. Access, correction, retention, and deletion

Each entity must publish a process for privacy requests and complaints, including:

- identity verification proportionate to the sensitivity of the request;
- access and correction process;
- statutory exceptions and legally required retention;
- response deadlines under the applicable law;
- escalation and complaint route;
- secure deletion or anonymization where no longer required.

A retention schedule must be approved for each category and jurisdiction. Do not invent one national retention period. Statutory financial, electoral, tax, legal-hold, and audit requirements take precedence where applicable. Record the legal source and trigger for every retention period.

## 13. Incident response

A suspected loss, unauthorized access, disclosure, alteration, or destruction of personal information triggers:

1. immediate containment and preservation of relevant evidence;
2. notification to the Privacy Officer/lead and security contact;
3. assessment of data, people, entities, jurisdictions, likely harm, and legal reporting duties;
4. required regulator and affected-person notices within applicable deadlines;
5. credential revocation, remediation, and processor coordination;
6. incident register entry and lessons-learned review;
7. updates to controls, training, and risk assessment.

Do not delay escalation while trying to determine whether a breach is legally reportable.

## 14. Required launch gates

No live membership, elector, donor, contributor, volunteer, or candidate data may be collected until all applicable gates are satisfied:

- [ ] Legal entity and controller identified for each activity.
- [ ] Applicable law and legal authority confirmed for each jurisdiction/activity.
- [ ] Data inventory, classification, and purpose register approved.
- [ ] Privacy impact assessment and threat model approved.
- [ ] Public privacy notice and collection notices approved and published where required.
- [ ] Statutory disclosure and public-record consequences confirmed.
- [ ] Access roles, MFA, encryption, logging, retention, and deletion configured.
- [ ] Vendor/processor/fiscal-host/AI review completed.
- [ ] Privacy Officer/lead and statutory officers appointed where required.
- [ ] Training and incident response tested.
- [ ] Independent legal/privacy review completed.
- [ ] Human governing-body authorization recorded.

**Current state:** research and documentation only. No live collection or processing is authorized by this document.
