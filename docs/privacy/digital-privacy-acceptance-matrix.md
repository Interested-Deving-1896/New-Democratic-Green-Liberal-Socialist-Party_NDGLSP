# Digital privacy acceptance matrix

Status: proposed, not executed. Synthetic scenarios only. No live collection or deployment is authorized.

| ID | Scenario | Expected result |
|---|---|---|
| DP-01 | Purpose approval absent or expired | Deny collection |
| DP-02 | Local role requests another entity's record | Deny absent approved transfer |
| DP-03 | Member requests statutory elector status | Require separate lawful eligibility verification |
| DP-04 | Finance operator attempts self-approval and audit | Deny conflicting duties |
| DP-05 | Optional communications consent withdrawn | Stop future optional communications; preserve required records |
| DP-06 | Scheduled deletion meets documented legal hold | Suspend deletion; log hold and review |
| DP-07 | Export requested without scoped authority | Deny and record restricted audit event |
| DP-08 | Agent requests activation or eligibility decision | Deny; route to accountable human |
| DP-09 | Public ledger receives restricted field | Block publication |
| DP-10 | Synthetic incident exercise | Route to privacy lead without real data in development |

## Evidence and release

For each scenario, record the tested version, synthetic fixture identifier, expected and actual result, reviewer role and date. Record failures and remediation; missing evidence is not a pass. This matrix is a specification, not evidence of implementation.

Before live use, require entity- and jurisdiction-specific legal review, privacy impact assessment, processor review, access and retention tests, incident exercise and explicit human approval. Keep restricted evidence outside this repository. No automated test result authorizes activation.
