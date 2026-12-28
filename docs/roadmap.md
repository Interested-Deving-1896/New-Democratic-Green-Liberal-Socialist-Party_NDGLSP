# NDGLSP development roadmap

> All items below are project work proposals. No constitutional text, platform plank, legal structure, or launch plan is adopted by this roadmap.

## Workstream 1 — source of truth and decisions
- Preserve the uploaded Gemini discussion as the founding source.
- Maintain a terminology map and source-to-document traceability.
- Record every material amendment with rationale, reviewer, date, and status.
- Separate source-derived proposals, independently verified facts, options, and approved decisions.

## Workstream 2 — governance and constitution
- Refine the four-layer stack and seven-level organizing model.
- Define branch creation, recognition, delegation, representation, and dispute resolution.
- Resolve membership categories and voting eligibility without conflating internal membership with statutory elector declarations.
- Design fair petition, referendum, confidence, appeal, and conflict-of-interest processes.
- Keep numerical thresholds from the source as unratified options until deliberated.

## Workstream 3 — jurisdiction and legal validation
- Use `docs/organization/jurisdiction-matrix-template.md` to map each province/territory and exact local authority.
- Distinguish internal chapters, incorporated associations, registered parties, electoral district associations, elector organizations, and candidate committees.
- Keep Indigenous governments and rights-holders outside the party's proposed branch hierarchy and respect their distinct status.
- Record source versions, effective dates, checked dates, and independent review for every legal claim.
- Incorporate the 18 December 2026 federal/BC legal research addendum, especially the Canada Elections Act sections 446.2–446.7 privacy regime and its scoped interaction with BC privacy law; obtain counsel review before relying on it.
- Use `docs/compliance/bc-jurisdiction-and-entity-research-2026-12-18.md` as the first jurisdiction-specific implementation sheet; it corrects the LECFA citation for the 50-member threshold to s. 30.07 and maps BC local authorities separately.
- Use `docs/compliance/bc-provincial-party-and-finance-research-2026-12-18.md` for the distinct provincial Election Act party pathway, registration prerequisites, annual reporting, contribution eligibility/limits, and membership-dues implications. Resolve entity choice and obtain electoral-finance advice before any dues, contributions, or registration activity.
- Use `docs/compliance/ontario-provincial-party-and-municipal-finance-research-2026-12-18.md` for Ontario's distinct EFA registration routes, contribution and membership-fee rules, transfer restrictions, and municipal-election firewall. Do not model Ontario municipal chapters as party-controlled electoral organizations.
- Use `docs/compliance/alberta-provincial-party-and-finance-research-2026-12-19.md` for Alberta's three party-qualification routes, mandatory eligible incorporation, finance/reporting research, and municipal/local-party separation. The proposed NDGLSP name has a high-priority unresolved conflict with restricted words listed in an older Elections Alberta guide; obtain current written regulator confirmation before any name reservation or public branding. Reconcile all older guide details against the post-Bill-54, Bill-14, and Bill-23 legislation.
- Use `docs/compliance/saskatchewan-provincial-party-and-finance-research-2026-12-19.md` for Saskatchewan's 2,500-voter petition route (with geographic distribution), E-509/E-510 forms, chief official agent/auditor roles, contribution rules, tax-credit pathway, and the distinction between constituency associations and internal organizing tiers. Confirm the current Act and local-election rules before any activity.
- Use `docs/compliance/manitoba-provincial-party-and-finance-research-2026-12-19.md` for Manitoba's 2,500-voter petition route outside an election period (or four-seat route), five-candidate route during a general-election period, current party-name rules, financial officer/auditor requirements, $5,000 annual contribution limit, $25 cash cap, membership-fee treatment, March 31 annual reporting, four-month election reporting, and advertising-code requirement.
- Use `docs/compliance/manitoba-municipal-election-finance-research-2026-12-19.md` for the separate candidate-centred municipal regime under *The Municipal Act*, municipal bylaw-set expense limits, $1,500/$750 candidate contribution ceilings, Winnipeg-specific rules, and the distinction from provincial-party/third-party financing. Verify each municipality's current bylaw and Senior Election Official instructions before any activity.
- Continue one jurisdiction at a time; do not assume that a shared affiliation agreement creates one legal entity or permits cross-border transfers.

## Workstream 3A — governance operating model
- Use `docs/governance/operating-model.md` to define decision classes, member rights, meeting procedures, delegated authority, conflicts, due process, and appeals.
- Treat source-proposed petition and referendum thresholds as options pending member deliberation.

## Workstream 3B — policy development controls
- Use `docs/policy/proposal-template.md` for jurisdiction, evidence, cost, alternatives, trade-offs, implementation, and measurable outcomes.
- Use `docs/policy/constitutional-authority-map.md` as a preliminary federal/provincial/local authority screen; its entries are research leads, not final legal determinations.
- Require all four-layer review notes and record dissent and uncertainty.
- Build separate federal, provincial/territorial, and local legal matrices.
- Verify current Elections Canada and provincial/territorial electoral authority requirements.
- For any BC pilot, identify the exact local authority and legal form before relying on local elector-organization rules.
- For Ontario, assess provincial party, constituency-association, and municipal third-party-advertiser rules separately; no municipal-party financial involvement is assumed.
- For Alberta, assess provincial party registration, the required incorporated form, local-party rules in Edmonton and Calgary, and other municipal election rules separately; do not treat a provincial registration as local electoral authorization.
- For Saskatchewan, verify the party petition and officer requirements, current contribution/tax-receipt rules, and municipal law separately; do not treat constituency associations or internal chapters as a universal local electoral structure.
- For Manitoba, assess provincial registration, petition and financial-officer requirements, membership-fee contribution treatment, reporting and advertising obligations, and municipal law separately. Do not infer that constituency associations create an unrestricted seven-tier branch structure.
- Validate party name, corporate structure, financial-agent roles, contribution/expense rules, reporting, and privacy obligations.
- Record primary-source URL, version/effective date, checked date, exact claim, jurisdiction, and reviewer.

## Workstream 4 — policy platform
- Expand each of the four layers into policy proposals.
- Assign each proposal to the government level that actually has authority.
- Add costing, implementation options, distributional and environmental impact, labour implications, measurable outcomes, and trade-offs.
- Do not present proposals as adopted platform commitments.

## Workstream 5 — BC pilot feasibility
- Compare candidate local jurisdictions and applicable legal pathways.
- Verify all membership/elector thresholds, forms, deadlines, official roles, contribution rules, and disclosure duties against current Elections BC materials and legislation.
- The reviewed Elections BC overview supports a minimum of 50 members in each jurisdiction for elector-organization registration; recheck the current guide and exact local route before relying on it. Treat the source's 75-person figure as an optional planning buffer, not a statutory requirement identified in the reviewed sources.
- Do not collect signups or personal information while the legal and privacy gates remain unresolved.

## Workstream 6 — privacy and data governance
- Complete a privacy impact assessment before selecting any membership, CRM, survey, mailing, or payment system.
- Define data controller roles, purpose limitation, consent, retention, access, security, breach response, and service-provider review.
- Use synthetic fixtures only in development and tests.
- Keep all personal membership and donor records out of this public repository.

## Workstream 7 — non-election finance
- Evaluate Open Collective and alternatives for non-election community projects only.
- Verify terms, fiscal-host arrangements, fees, tax/accounting implications, and Canadian availability.
- Keep statutory campaign funds, contributions, expenses, accounts, and filings segregated under the legally responsible financial officer.
- Do not process funds through repository automation.

## Workstream 8 — digital infrastructure and accessibility
- Define a public website, accessible documentation, bilingual/localization approach, issue and proposal intake, and transparent decision records.
- Design any future member platform only after privacy, legal, threat-model, and governance review.
- Require accessibility testing, security review, backups, and incident response.

## Workstream 9 — founding and launch readiness
- Use `docs/compliance/readiness-gates.md` as the required staged approval model.
- Keep repository CI and FSA planning read-only; legal filings, financial operations, data collection, and public launch require separate human authorization.
- Use `docs/digital/architecture.md` to define security, privacy, accessibility, and public/private data boundaries before selecting services.

## Workstream 9A — founding and launch readiness
- Prepare founding-group review materials, draft communications, decision records, and a public FAQ.
- Require documented approval of governance, privacy, legal, finance, and communications gates.
- Do not claim registration, official status, electoral eligibility, or government affiliation unless verified and authorized.


## Jurisdiction research continuation — Nova Scotia

- Use `docs/compliance/nova-scotia-provincial-party-and-finance-research-2026-12-20.md` for the *Elections Act* s. 180 party definition, petition of at least 25 electors in each of 10 electoral districts, Form 3, two principal officers, official agent(s), auditor, party accounts, $5,000 resident-individual annual contribution cap, $100 annual cash cap, and April 30 reporting.
- Before relying on this snapshot, reconcile the 26 March 2025 statutory consolidation with all 2026 amendments, regulations, current Elections Nova Scotia forms, and current Chief Electoral Officer instructions. Research Nova Scotia municipal-election finance separately.


## Federal registration and privacy research — 20 December 2026

- Use `docs/compliance/federal-party-registration-and-privacy-research-2026-12-20.md` as the current federal registration snapshot: three-stage application/eligible/registered pathway; 250 member-elector declarations; leader plus three officers; privacy officer, chief agent, auditor; name rules; annual Registry confirmation; and the assets/liabilities filing after registration.
- The current `Canada Elections Act` consolidation reviewed is current to 12 November 2026 and last amended 16 September 2026. Sections 446.2–446.7 establish a scoped federal privacy regime for eligible and registered parties and persons/entities acting on their behalf in the specified candidate-support context. Do not generalize this into a blanket exemption for every provincial, local, incorporated, or non-election activity.
- Before any federal application or personal-data processing, verify current EC 20400/EC 20401 forms, the current statutory and handbook filing calendar, privacy policy requirements, and the entity/activity-specific privacy analysis with qualified counsel.
- No elector declarations, appointments, filings, contributions, candidate endorsements, or campaign operations are authorized by this research.


## Jurisdiction research continuation — Prince Edward Island

- Use `docs/compliance/prince-edward-island-provincial-party-and-municipal-finance-research-2026-12-20.md` for the *Election Act* s. 24 qualification routes (including the 0.35% petition formula), $1,000 fee, name-confusion test, official-agent/auditor sequence, PEI-resident individual contributions, $3,400 2026 contribution limit, party membership fees as contributions, annual/election reporting, and the separate municipal candidate-centred bylaw regime.
- Treat the proposed NDGLSP name as an unresolved regulator-screening issue because the current registered-party list includes the PEI Green Party, Liberal Association, and NDP; obtain written Elections PEI guidance before signatures or public identity expenditure.
- The accessible *Election Expenses Act* consolidation is current only to 28 November 2019. Reconcile all amendments, current forms, and CEO guidance before reliance. The 2026 municipal election is past; the Elections PEI voter page lists 4 November 2030 as the next scheduled general municipal election.
- PEI expressly treats political-party membership fees as contributions. Do not transplant the source's proposed membership fee or BC dues assumptions. Do not use Open Collective for party/candidate campaign funds; verify any genuinely separate community project and ensure it does not confer a contribution or in-kind benefit on the party.
- No PEI petition, registration, appointment, account, dues, contribution, member-data collection, municipal slate, or campaign activity is authorized or performed by this research.


## Jurisdiction research continuation — New Brunswick

- Use `docs/compliance/new-brunswick-provincial-party-and-municipal-finance-research-2026-12-20.md` for *Elections Act* ss. 131–133: new party leader elected by convention, district associations in at least 10 electoral districts, and undertaking to present at least 10 official candidates; application/affidavit requirements; and name-confusion screening.
- Reconcile Bill 18, *An Act to Amend the Political Process Financing Act*, which received Royal Assent on 11 December 2026 and commenced on assent under *Interpretation Act* s. 3(2): only ordinarily resident individuals may contribute/finance; $3,000 2026 combined party/district-association limit increases by $50 on 1 January 2027 and each year thereafter. Confirm transition handling for pre-assent 2026 activity.
- Do not treat district associations as a universal municipal branch tier. The 2026 Elections NB local-government guide describes a separate candidate-centred local regime with no contribution/expense statements or spending limits; verify exact local law and advertising restrictions before activity.
- The PPFA's $25 annual membership-dues exception differs from BC and Ontario. Do not create a national dues policy from provincial-specific exemptions.
- No party name, district association, leadership convention, candidate undertaking, dues, contribution, local slate, or campaign activity is authorized or performed by this research.


## Jurisdiction research continuation — Newfoundland and Labrador

- Use `docs/compliance/newfoundland-and-labrador-provincial-party-and-municipal-finance-research-2026-12-20.md` for *Elections Act, 1991* s. 278's three registration routes (12 candidates at the last general election, 12 after writ, or 1,000 eligible elector signatures outside a campaign), no registration fee, CFO/auditor, audited assets/liabilities statement, and party-name confusion test.
- NL's current Elections NL guidance permits natural persons, corporations, and trade unions to contribute; it states no contribution amount limit, while retaining own-funds, public disclosure above $100, traceable-payment, depository, and expense-limit rules. Party membership dues up to $25 annually are exempt; do not transplant this to other provinces.
- The Elections NL public registration page says appoint both CFO and auditor before application, while *Elections Act* s. 302 sets the auditor appointment within 30 days after registration; reconcile in writing before any filing.
- Municipal elections have a distinct *Municipal Elections Act* disclosure regime; elected candidates file within 90 days and disclose contributions above $100 (subject to municipal regulations). The Act was under review in late 2026; check the outcome and local regulations before any activity.
- No party name, petition, registration, CFO/auditor appointment, dues, contributions, local organization, or campaign activity is authorized or performed by this research.


## Jurisdiction research continuation — Québec

- Use `docs/compliance/quebec-provincial-and-municipal-party-authorization-finance-2026-12-20.md` for the 1 July 2026 *Election Act* codification: provincial party authorization requires 100 qualified-elector member support slips, a $500 refundable deposit, a two-candidate undertaking, name screening/reservation (up to six months), and continuous maintenance of 100 qualified-elector members with valid cards.
- Québec's provincial party authorities are statutorily organized at electoral-division, regional, or Québec level; they are not a uniform seven-tier government hierarchy. A party must submit a 100-member name/address list by April 30 and its annual audited financial report by April 30; election-expense return is due by day 90 after polling.
- Member support slips become public information after authorization except phone/email; the annual member list is also submitted to the CEO, whose access/public status must be confirmed. This is a high-priority privacy/data-minimization gate. No real member/elector data may enter Git or public trackers.
- Provincial contributions are elector-only, generally $100 per calendar year plus a separate additional $100 in a general-election or qualifying by-election context. Annual dues up to $25 are permitted regardless of age; excess is a contribution requiring a qualified elector. Corporate/union contributions are prohibited.
- Municipal party authorization is separate: 100/50/25 member signatures based on municipality population for municipalities of 5,000 or more; under 5,000, candidates may form tickets recognized by the returning officer. Municipal party contributions and tax-credit rules are distinct; school elections require separate analysis.
- No name reservation, membership recruitment, authorization, deposit, account, dues, contribution, or campaign activity is authorized or performed by this research.


## Jurisdiction research continuation — Yukon

- Use `docs/compliance/yukon-territorial-party-registration-and-finance-2026-12-20.md` for *Elections Act* ss. 44–47: 100 member signatures from persons who would be eligible Yukon electors, no registration fee, meeting with the CEO before application, name confusion screening, no advance name reservation, and at least two candidates in every general election.
- Elections Yukon currently reports no contribution amount limit and allows contributions from individuals, corporations, partnerships, trade unions, political parties, and other entities; residency is not a barrier. Anonymous contributions above $50 are prohibited; unincorporated-group contributions above $50 require source statements; names/communities above $250 are publicly disclosed.
- Annual party revenue return is due March 31. Current Elections Yukon guidance says election-financing returns are due 90 days after return of writ, while the accessible Act copy s. 391 says election-expense return within 60 days. Obtain written CEO instructions and use the current forms; do not infer one deadline.
- The current party information page lists three parties while the May 2026 report includes a fourth (Yukon Freedom Party); request the current register before name screening. NDGLSP's “New Democratic” and “Liberal” wording requires CEO review.
- Municipal/LAC and school board/council elections are separate from territorial party registration; no municipal party authorization route was established by this research. Verify each local regime independently.
- No application, signature collection, elector-list access, name reservation, registration, dues, contributions, or campaign activity is authorized or performed by this research.


## Jurisdiction research continuation — Northwest Territories

- Use `docs/compliance/northwest-territories-electoral-model-and-candidate-finance-2026-12-20.md` to record that Elections NWT currently identifies **no territorial party-registration mechanism** under the existing *Elections and Plebiscites Act*. Bill 58 (*Elections Act*) was introduced in October 2026 and is pending committee review, with a report requested for February 2027. The as-introduced bill does not create an express party-registration/party-finance framework, but proposes candidate-centred finance and third-party sponsor/election-advertising controls. Treat it as a bill, not law; recheck amendments, passage, commencement and current regulator guidance before relying on it.
- Under the current framework, candidate campaigns are the regulated electoral-finance unit: only eligible NWT residents/entities may contribute; the existing contribution and spending rules must be checked against the current Act and guidance. Bill 58 as introduced proposes a $1,500 per-contributor candidate cap, $30,000 candidate spending cap, and separate registered-third-party sponsor controls; those proposed figures are not current law.
- Contributions cannot be accepted until a person becomes an official candidate; the Candidate's Financial Report is due within 60 business days after polling day and becomes public. Local municipal and school elections are separate, with no party-registration route established by this research.
- Next Territorial General Election is listed by Elections NWT as 5 October 2027. This is calendar awareness only, not authorization for candidate recruitment, endorsement, fundraising, spending, or campaign activity.
- No party registration, local party, candidate, Official Agent, campaign account, contribution, or campaign activity is authorized or performed by this research.


## Jurisdiction research continuation — Nunavut

- Use `docs/compliance/nunavut-electoral-model-and-candidate-finance-2026-12-20.md` to record that the reviewed *Nunavut Elections Act* provides a candidate/financial-agent electoral-finance framework, not a formal territorial party-registration or party-finance process. Confirm this with Elections Nunavut before treating it as a final legal conclusion.
- The Act prohibits election campaigning by non-resident individuals and by corporations/other entities that are neither established under Nunavut law nor carrying on compliant business in Nunavut, subject to a narrow good-faith support/public-policy statement exception. Contributions are only accepted during the election period after candidate acceptance and by the financial agent.
- Individual/corporate/unincorporated-association contributors are capped at $2,500 per candidate per election period, with transportation/accommodation exception; anonymous contributions are capped at $100 each and $2,500 total, with a distinct fundraising-event reporting rule. Unincorporated associations must provide source lists or make them publicly inspectable when they have more than 25 sources.
- Candidate expenses are capped at $30,000 including pre-election and election spending, with narrow travel/childcare/disability exceptions. Financial agent opens the account before contributions and no later than 21 days before election day; return due by end of post-election period (generally 60 days) and becomes public.
- Elections Nunavut administers territorial, municipal, and DEA elections; next municipal general election listed as 25 October 2027. Verify exact Part VII application and forms by event.
- No party registration, candidate, financial agent, contribution, local slate, or campaign activity is authorized or performed by this research.


## Cross-Canada architecture and compliance synthesis

- Use `docs/compliance/canadian-jurisdiction-comparison-matrix-2026-12-20.md` as the current comparative index for all 13 jurisdictions plus federal. It records the non-portability of party-registration routes, contribution eligibility/limits, membership-fee treatment, municipal party/third-party regimes, and the candidate-centred/no-party-registration models in NWT and (subject to CEO confirmation) Nunavut.
- Keep the seven proposed levels as conceptual internal governance labels only. Each jurisdiction requires an explicit mapping to actual statutory party authorities, electoral districts, municipal parties, local elector organizations, candidate committees, or non-partisan local bodies.
- Separate internal membership, statutory elector status, contributor eligibility, and candidate eligibility. No cross-jurisdiction financial pooling, shared dues, fiscal hosting, or data reuse without a specific legal basis and jurisdiction-specific privacy/finance review.
- Preserve the Indigenous government/rights-holder distinction; Indigenous governance is not a subordinate party tier.
- All matrix amounts and deadlines are research snapshots; refresh before future-year planning and obtain regulator/counsel confirmation before operational reliance.


## Privacy engineering and data-governance workstream

- Adopt `docs/privacy/data-governance-architecture.md` as the proposed control baseline only after independent legal/privacy review. It separates legal entities and activities, classifies data, prohibits default central data lakes, and establishes collection, access, transfer, retention, disclosure, and incident gates.
- Use `docs/privacy/privacy-impact-assessment-template.md` before any new or materially changed personal-information processing. Complete separate PIAs by legal entity, jurisdiction, and purpose.
- Do not put real member, elector, petition, donor, contributor, volunteer, candidate, or beneficiary data in GitHub, issues, PRs, CI logs, artifacts, public ledgers, or synthetic fixtures. No live collection until the PIA, privacy notice, legal authority, controls, training, and human approval gates are complete.
- Resolve Québec support-slip/public-record implications and annual member-list status; federal CEA privacy provisions remain scoped to covered federal contexts; assess BC PIPA and other laws by entity/activity.
- Keep Open Collective limited to genuinely separate community-project evaluation; no campaign-fund or personal-data integration without specific legal and processor review.


## Policy development and platform workstream

- Apply `docs/policy/policy-development-framework.md` to every plank. Preserve the founding discussion's Democratic Integrity, Eco-Health Impact, Public Asset & Labour, and Community Wealth committee names and criteria, alongside inverted subsidiarity and the four-layer stack.
- Use `docs/policy/policy-plank-template.md` to require jurisdiction/authority mapping, evidence, cost ranges, alternatives, distributional impacts, rights-holder input, privacy/accessibility, measurable outcomes, and explicit member adoption records.
- Do not treat the seven-level concept as a universal government hierarchy; each policy must be assigned to the actual competent authority. Indigenous rights-holders remain distinct.
- No AI or committee may auto-adopt policies or make public commitments. Only the member body authorized by adopted constitution/bylaws can confer adopted-platform status.


## Governance package — 20 December 2026

- Review `docs/governance/constitution-draft.md` as an expanded discussion draft; it remains unadopted and has no legal effect.
- Use `docs/governance/decision-rights-and-eligibility-matrix.md` to keep internal membership, statutory elector/declarant status, petition eligibility, contribution eligibility, candidacy, regulated officers, volunteers and community participation distinct.
- Use `docs/governance/internal-voting-and-meeting-procedures-options.md` to deliberate meeting, internal election, petition, referendum, endorsement, discipline and appeal procedures.
- Founding members must decide all reserved matters, quorum, notice, voting eligibility, delegation, branch recognition, committee mandates, discipline and appeals before ratification.
- The source's age-14 internal membership proposal and 10%/25%/60% thresholds remain explicitly unratified. Do not use them operationally.
- Obtain independent constitutional, electoral-finance, privacy and governance review before adoption. No membership data, statutory declarations, funds, legal filings or endorsements are authorized.


## Live form and reporting reconciliation — 28 December 2026
- Use `docs/compliance/live-form-and-reporting-reconciliation-2026-12-28.md` for the current form/reporting source check across Nova Scotia, Ontario, Manitoba, PEI, Newfoundland and Labrador, Yukon, and Nunavut.
- Correct the Yukon Elections Act s. 391 note: the accessible text and Elections Yukon reporting page both state 90 days after return of the writ; the prior 60-day statement is superseded.
- Keep Nova Scotia Bill 205 and Form 3, Ontario's v2025-01 CFO handbook, Manitoba's 25 December HTML versus 18 November bilingual PDF, PEI's 2026 forms/reporting pages, NL's Form 301 and CFO/auditor timing, and Nunavut Part VII/DEA distinctions under explicit currentness gates.
- No personal data, elector lists, petition signatures, filings, finance, campaign activity or launch operations are authorized by this research.


## Federal and BC live-form refresh — 28 December 2026

- Use `docs/compliance/federal-bc-live-forms-refresh-2026-12-28.md` for the current Elections Canada EC 20400 (2026/04) form, federal Act currency to 29 November 2026, and Elections BC's current elector-organization registration and campaign-finance guidance.
- Replace the earlier federal statutory currency date of 12 November 2026 with 29 November 2026; keep annual 30 June confirmation and next triennial member declaration deadline of 30 June 2028 under s. 407.
- For a BC local elector organization, preserve the 50-elector threshold in each jurisdiction, two responsible principal officials, financial agent, campaign account, and Elections BC forms 4461–4465. Do not use the source discussion's E2–E6 labels.
- Treat BC elector-organization membership fees as campaign contributions. The $1,429.70 local contribution limit and related indexed values are 2026-only; obtain 2027 limits before any future-year analysis.
- The 17 October 2026 BC general local election date is historical. No future deadline or pilot jurisdiction is inferred.
- No elector/member/contributor data, accounts, dues, contributions, appointments, filings, endorsements, expenses, campaigns or launch activity are authorized.
