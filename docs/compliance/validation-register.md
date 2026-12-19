# Legal and factual validation register

This register tracks claims and assumptions in the founding discussion that must be verified before implementation. The source discussion is a proposal, not an authoritative legal source.

## Verification rules

- Prefer current official legislation, regulations, electoral authority guidance, official forms, and regulator publications.
- Record source URL, publication/update date, date checked, exact requirement, applicable entity/jurisdiction, and reviewer.
- Separate law from regulator guidance and from the party's own policy choices.
- If uncertain, mark **unverified** and do not operationalize.
- Recheck before every election cycle and after legislative changes.

## Priority items

| ID | Topic / source claim | Jurisdiction | Status | Required evidence / next action |
|---|---|---|---|---|
| V-001 | Federal registration application, roles, elector declarations, privacy policy, annual/triennial obligations, and transition from eligible to registered party. | Federal | Partially verified; statutory cross-check outstanding | Current Elections Canada checklist identifies a leader, at least three officers, privacy officer, chief agent, auditor, at least 250 elector declarations, and a bilingual published privacy policy. Cross-check current Act and live forms. The March 2026 handbook found in this review is archived and no longer in effect. See `docs/compliance/legal-research-2026-12-17.md`. |
| V-002 | Provincial/territorial party registration and financial reporting rules. | Each province/territory | Unverified | Build a separate official-source matrix for every jurisdiction; do not generalize from Ontario or BC. |
| V-003 | BC local elector-organization legal form, member threshold, official roles, and registration timing. | British Columbia | Partially verified; entity/jurisdiction review outstanding | Current Elections BC overview confirms at least 50 members in each jurisdiction and that only registered elector organizations may endorse candidates, receive campaign contributions, or incur election expenses. The linked registration guide lists at least two responsible principal officials, a financial agent, and a campaign account. Confirm the exact authority, current forms, and current LECFA before action. |
| V-004 | BC elector-organization registration forms and filing route. | British Columbia | Partially verified; current versions to confirm | The currently linked Elections BC registration guide lists forms 4461–4465 (Authorization, Administration, Account Information, Financial Agent Appointment, Statement of Assets and Liabilities). The Gemini source's E2–E6 reference was not confirmed. Recheck the live forms page and exact jurisdiction before use. |
| V-005 | BC contribution eligibility, campaign accounts, expense controls, and disclosure deadlines. | British Columbia | Partially verified; annual limits and details require refresh | Elections BC states eligible contribution sources are BC residents who are Canadian citizens or permanent residents; a separate campaign account is required for each election campaign; reports are due within 90 days after General Voting Day, annually by March 31, and within six months after deregistration. Annual contribution limits change; verify the applicable calendar-year amount. The source's $50 anonymous-contribution claim remains unverified. |
| V-006 | Candidate age, citizenship, residency, and other nomination qualifications. | Each authority | Unverified | Confirm official nomination requirements for the precise office and election. |
| V-007 | PIPA applicability and privacy obligations for the intended legal entity and its service providers. | British Columbia | Partially verified; implementation review outstanding | OIPC's 28 April 2026 Political Campaign Activity Guidance states PIPA applies to collection, use, and disclosure of personal information by political parties in BC. Entity/activity-specific analysis, privacy program, service-provider review, and counsel review remain outstanding. |
| V-008 | Proposed membership age, one-member/multi-tier voting, internal referendums, and recall/confidence thresholds. | Internal governance / all | Policy choice + legal review | Define scope and due process; distinguish internal endorsement from statutory public-office recall. |
| V-009 | Open Collective hosted service, fiscal-hosting terms, country/payment support, and legal suitability. | Platform / Canada | Unverified | Review current platform terms, fees, product architecture, payment availability, fiscal-host agreement, and legal/tax advice. |
| V-010 | Public display or mirroring of campaign finance records through an open ledger. | All electoral jurisdictions | Unverified / high risk | Do not implement without regulator/counsel confirmation; statutory disclosure channels remain authoritative. |
| V-011 | Indigenous rights, title, treaty obligations, consultation/accommodation, and Indigenous jurisdiction. | All relevant jurisdictions | Requires substantive policy work | Engage rights-holders respectfully; use official legal sources and Indigenous-led materials; do not treat Indigenous governments as party branches. |
| V-012 | Use of the proposed party name, acronym, branding, and shared affiliation across legally separate entities. | Federal and subnational | Unverified | Check name availability, registration restrictions, trademark/domain conflicts, and affiliation rules. |

## First-pass official research snapshot

See [`legal-research-2026-12-17.md`](legal-research-2026-12-17.md) for dated source notes and corrections. The federal Elections Canada checklist and current Elections BC elector-organization overview support some initial requirements, but this is not a complete legal opinion or authorization to act. The March 2026 Elections Canada handbook located during research is explicitly archived and no longer in effect.

## Research log template

For each verified item, add:
- **ID:**
- **Jurisdiction / entity:**
- **Question:**
- **Official source(s):**
- **Exact provision or guidance:**
- **Effective / updated date:**
- **Date checked:**
- **Conclusion:**
- **Implementation impact:**
- **Reviewer:**
- **Next review date:**

## Release gate

No document should be marked "approved for operational use" until all relevant validation items are resolved, the responsible human officers have reviewed it, and the required professional advice or regulator confirmation has been obtained.
