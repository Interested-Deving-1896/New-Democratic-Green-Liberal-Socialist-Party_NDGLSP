# Fork-Sync-All integration

## Objective

Use Fork-Sync-All (FSA) as the repository engineering and automation layer for NDGLSP, following the manifest/schema/validator/read-only-planner/CI pattern used for Canada Government Engine.

## System boundary

- **NDGLSP repository:** authoritative home for party proposals, draft governance, policy, organizational design, research evidence, and decisions.
- **FSA:** project-profile validation, deterministic planning, documentation checks, issue/PR workflow support, and later approved repository-maintenance automation.
- **GitHub Actions:** repeatable, least-privilege checks on proposed changes.
- **Human decision-makers:** retain authority over policy, constitution, membership, legal form, finances, candidate endorsement, registration, and public launch.

FSA does not become the party's governing body and does not decide political positions.

## Current implementation

- `config/fsa-project-profile.yml` records the NDGLSP project identity, four-layer stack, seven organizing levels, workstreams, and hard safeguards.
- `schemas/ndglsp-project-profile.schema.json` defines the machine-readable contract.
- `scripts/validate_project_profile.py` fails closed on schema violations and duplicate workstream identifiers.
- `.github/workflows/validate-ndglsp-profile.yml` runs read-only validation and regression tests for relevant pull requests and pushes.
- The FSA-side project profile and deterministic planner are developed separately in the FSA repository.

## Operating rules

1. Keep the repository public, but never publish personal or sensitive records.
2. Treat the Gemini discussion as the source proposal; distinguish source wording, verified fact, research inference, and human decision.
3. Do not turn draft documents into adopted policy by automation.
4. Keep campaign and regulated electoral finance outside this automation scope.
5. Do not collect membership, elector, volunteer, or donor data in GitHub.
6. Do not register entities, submit forms, contact regulators, endorse candidates, or conduct campaign activity through FSA.
7. Require explicit human review for legal, governance, finance, privacy, candidate, and public-launch decisions.
8. Keep merge, release, deployment, and live write permissions separately gated.

## Relationship to Canada Government Engine

CGE and NDGLSP share an engineering pattern, not a domain schema. CGE's government-source inventory and jurisdiction-specific import rules must not be copied wholesale into NDGLSP. NDGLSP's FSA profile has its own contract and political/organizational safeguards.
