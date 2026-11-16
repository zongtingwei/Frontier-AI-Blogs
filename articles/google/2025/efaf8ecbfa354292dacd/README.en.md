# Google Workspace tests SSF security-signal reception and session revocation in closed beta

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-10

The blog described Google Workspace implementing an SSF Receiver to ingest CAEP signals, supporting the OpenID Foundation’s standardized cross-system communication between security platforms. The closed beta used session revocation as an example: receiving a revocation signal automatically invalidated the user’s session to reduce access time for a potentially compromised session; at the time, Enterprise Plus customers and interested security-platform partners were invited to apply, with gradual onboarding planned.

## Practical use

It provides an integration reference for administrators and security platforms assessing tests of cross-system session revocation through CAEP signals sent to Workspace.

## Evidence and limitations

The feature was in closed beta, applying did not guarantee admission, customer eligibility was listed as Enterprise Plus, and there was no end-user setting. The source provided no measurements of response latency or reductions in security incidents.

[Source](https://workspaceupdates.googleblog.com/2025/09/enhancing-security-outcomes-shared-signals-framework-beta.html)
