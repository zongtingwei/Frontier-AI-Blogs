# Using LLMs to Secure Source Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-27

Drawing on experience from Anthropic's security teams, the article presents a six-step workflow: threat modeling, sandbox isolation, vulnerability discovery, independent verification, tiered deduplication, and patch remediation. It notes that the bottleneck is shifting from discovery to downstream handling. The guide stresses defining trust boundaries, having an independent agent attempt to refute findings, and verifying patches via reproducible proofs of concept, regression tests, and re-attack checks; it also ships companion skills and a scanning framework, with humans ultimately responsible for fixes.

## Practical use

Serves as a reference for building code security scanning pipelines, especially helping teams plan verification and remediation capacity while reducing duplicate reports, false positives, and over-patching.

## Evidence and limitations

Effectiveness figures come from observations across different teams without unified evaluation conditions. Failure to generate a runnable proof of concept does not mean no vulnerability exists, and sandbox results depend on how closely the sandbox matches production.

[Source](https://claude.com/resources/articles/using-llms-to-secure-source-code)
