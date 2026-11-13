# Mapping AI-enabled cyber threats: Insights from the LLM ATT&CK Navigator

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-03

The report analyzes 13,873 malicious activity observations from 832 banned accounts, mapped to MITRE ATT&CK, and proposes the ARiES risk scoring scheme combining threat, model assistance capability, and actual or potential impact. Results show post-compromise operations correlate with higher risk, while actor skill, technique count, and access interface have limited discriminative power. Using GTG-1002 as an example, the article argues for supplementing existing taxonomies with autonomous chaining of attack stages and adjusting detection and defenses accordingly.

## Practical use

Offers security researchers and defenders an analytical framework for separating technique frequency from risk weighting and for identifying autonomous orchestration behaviors missed by conventional technique lists.

## Evidence and limitations

The sample only covers accounts that were detected, banned, and well-documented; ARiES includes model scoring and investigator judgments of potential impact, which do not equal proven actual harm. Detection improvements may affect time trends, and correlation alone cannot establish AI's causal contribution.

[Source](https://www.anthropic.com/research/attack-navigator)
