# Measuring LLMs' impact on N-day exploits

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-08

The study evaluates whether models can develop exploits for disclosed vulnerabilities based on public patches, distinguishing crash-triggering proofs of concept from actual code execution or privilege escalation. Officially reported, Claude Mythos Preview completed code-execution exploits for 8 of 18 Firefox engine patches and full chains to SYSTEM privileges for 8 of 21 Windows kernel vulnerabilities; the authors conclude the patch deployment window faces greater pressure and recommend faster updates and reducing vulnerability sources.

## Practical use

Gives defense teams an experimental reference for rethinking patch prioritization and deployment delays, and demonstrates a method using pre/post-patch comparisons and independent execution verification to distinguish crashes from valid exploits.

## Evidence and limitations

This is a controlled evaluation: Firefox used standalone jsshell and Windows a designated VM, with safety guards disabled for public model tests. Results do not cover target discovery, delivery, or detection evasion, and cannot be equated to real attack activity or success rates across all software.

[Source](https://www.anthropic.com/research/n-days)
