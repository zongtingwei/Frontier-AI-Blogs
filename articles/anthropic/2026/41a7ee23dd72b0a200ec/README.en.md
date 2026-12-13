# Using LLMs to secure source code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-27

The blog describes a six-step loop for source code security using Claude Opus: threat modeling, sandbox setup, vulnerability discovery, independent verification, deduplication and triage by root cause, and test-driven patch remediation, noting that discovery is now parallelizable and the bottleneck has shifted to verification and fixing. Anthropic reports that as of May 22, 2026, its open-source software scanning had disclosed 1,596 vulnerabilities, of which 97 had been fixed. The article gives concrete practices for each stage, such as independent verification agents, adversarial verification, building PoCs, and using threat models to calibrate severity.

## Practical use

Security teams can directly adopt the six-step workflow and the accompanying GitHub repository (defending-code-reference-harness) with its skills and autonomous scanning harness to build their own threat-model, scan, and verification pipelines. The prompt techniques and dedup/triage rules per stage can reduce false positives and downstream remediation burden.

## Evidence and limitations

The efficiency figures (e.g., '90% exploitable', 'near-zero false positives') come from self-reported experience by a small number of partner teams, not rigorous benchmarks. Model scanning results are stochastic, long-tail vulnerabilities won't drop to zero, all findings still need human verification and fixing, and sandbox-production mismatches can cause misses or false positives.

[Source](https://claude.com/resources/articles/using-llms-to-secure-source-code)
