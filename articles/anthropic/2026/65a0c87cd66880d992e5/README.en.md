# How Comcast and Booz Allen use Claude Mythos to find exploit chains and secure their codebases

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-06

Both companies use Claude Mythos via Project Glasswing to trace vulnerabilities missed by traditional scanners across code, configuration, and runtime behavior. In an assessment covering 258 critical systems, Comcast found an authentication bypass that engineers verified on running applications before fixing; Booz Allen traced unprotected startup security keys across two languages, finding bugs that could bypass device lock or wipe mechanisms. The cases stress that while the model broadens review coverage, candidate findings still require human verification, deduplication, and triage.

## Practical use

Gives security teams concrete approaches to cross-component review and clearly distinguishes candidate findings from confirmed and practically exploitable vulnerabilities, aiding verification and remediation workflow design.

## Evidence and limitations

Evidence comes from officially compiled customer cases, without full vulnerability details or independent controlled assessments; review speedup and staffing savings are company-reported and cannot be extrapolated to all codebases.

[Source](https://claude.com/resources/articles/how-comcast-booz-allen-use-claude-mythos-to-secure-their-codebases)
