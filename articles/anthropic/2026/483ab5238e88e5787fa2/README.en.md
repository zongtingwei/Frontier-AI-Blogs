# Using Claude to reduce the attack surface of code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-20

The article studies using Claude to examine default configurations, configuration combinations, and prematurely reachable code, reducing unnecessary attack surface by moving authentication or configuration checks earlier. Anthropic reports 493 issues found across 25 open-source projects and, using OpenSSH as an example, a patch that reduced code reachable by unauthenticated clients in default builds by roughly a fifth; the approach combines dynamic tracing, project tests, and black-box regression checks to evaluate behavior changes after restricting code access.

## Practical use

A reference for security auditing beyond fixing vulnerabilities one by one: examining when sensitive code is reachable, whether configurations weaken protections, and supporting fixes with runtime evidence and regression validation.

## Evidence and limitations

The 493 findings are attack-surface-related issues and cannot be equated with 493 independently exploitable vulnerabilities. Reducing reachable code does not eliminate unknown vulnerabilities, and the results do not prove equal benefits for all projects or deployments.

[Source](https://www.anthropic.com/research/attack-surface-reduction)
