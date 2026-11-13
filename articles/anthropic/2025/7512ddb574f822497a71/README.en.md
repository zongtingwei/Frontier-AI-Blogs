# Activating AI Safety Level 3 protections

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-22

Anthropic activated ASL-3 protections for Claude Opus 4 without first determining whether the model's capabilities actually require them, deploying the safeguards proactively ahead of a possible capability threshold. The measures target end-to-end misuse related to chemical, biological, radiological and nuclear weapons plus generic jailbreaks, combining Constitutional Classifiers, monitoring, and continuous patching. For weight security, over 100 controls are used, including two-person authorization and initial outbound bandwidth limits, aimed mainly at capable non-state attackers.

## Practical use

Provides an engineering reference for tiered deployment of frontier models, real-time input/output protection, and model weight protection, clarifying which threat ranges different measures address.

## Evidence and limitations

Activating ASL-3 does not confirm the model has crossed the capability threshold, and it does not cover all misuse or jailbreaks. Evidence of effectiveness comes mainly from official test descriptions, and false-positive rates and the maturity of security controls still require ongoing improvement.

[Source](https://www.anthropic.com/news/activating-asl3-protections)
