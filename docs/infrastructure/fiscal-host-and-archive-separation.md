# Fiscal-host and public-record archive separation

This note describes neutral infrastructure concepts only. It does not establish a funding arrangement or authorize fundraising, donations, payouts, membership payments, or political-finance activity.

## Platform, fiscal host and legal entity

Keep three roles distinct:
- **Platform:** software and services used to organize project pages, records, and workflows.
- **Fiscal host:** a separate organization that may receive and administer funds for accepted projects under its own policies and legal obligations.
- **Legal entity:** the organization or person that owns rights and bears legal responsibility for a project.

Open Collective is a platform ecosystem; Open Source Collective is a separate fiscal-host organization. A platform presence does not prove host acceptance, eligibility, fee terms, or legal status. These must remain unknown until independently verified. This repository does not seek or initiate host acceptance.

## Public records and decentralized storage

IPFS provides content addressing and retrieval mechanisms; it does not alone guarantee durable retention. Filecoin provides an incentivized storage market; an actual storage deal involves separate provider, payment, renewal, and retrieval obligations. Lotus is a Filecoin node implementation, not interchangeable with an IPFS gateway or pinning service.

Any future archival design should separately record:
- content identifier and artifact digest;
- source provenance and immutable revision;
- independent block/content verification;
- replication and retrieval test evidence;
- deal duration, renewal and recovery evidence, if ever authorized.

No content publication, pinning, paid storage deal, deletion, or provider credential use is authorized here. Public archives must not include personal member, contributor, donor, elector, or account information.

## Sources

- [Open Collective](https://opencollective.com/)
- [Open Collective GitHub organization](https://github.com/opencollective)
- [IPFS documentation](https://docs.ipfs.tech/)
- [Filecoin documentation](https://docs.filecoin.io/)
- [Lotus documentation](https://lotus.filecoin.io/)

This is an infrastructure boundary note, not fundraising or political persuasion material.
