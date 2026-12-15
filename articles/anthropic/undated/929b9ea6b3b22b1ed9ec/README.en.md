# How Doppel is building phishing defenses that repair themselves with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The official case study describes how Doppel uses Claude to build a self-healing detection system: when false negatives or false positives occur, Claude diagnoses the detection failure and proposes fixes, which are screened by an independent validator and a sealed holdout test set before human review and deployment. Per official figures, detection fix turnaround dropped from days or weeks to hours, sealed holdout accuracy rose from about 90% to 97% (as of December 2026), false positives on legitimate email fell about 68% with no drop in malicious email recall. In deep-dive testing, an investigation agent traced a single unflagged URL back to more than ten targeted phishing lures.

## Practical use

Shows a concrete architecture for deploying a self-repairing detection loop in enterprise security: model selection via gold-standard datasets and sealed holdout sets, separation between the fix-proposing model and the approval step, and evaluation restricted to detection logic that cannot be altered. Also useful is the idea of choosing models by cost per completed task rather than cost per token.

## Evidence and limitations

The data comes from Doppel's self-reported official case study in a specific enterprise environment and has not been independently evaluated; the deep-dive figure reflects a single October 2026 comparison, and accuracy gains are per official reporting. Every fix still requires human review and deployment, and the blog does not provide the full statistical methodology behind the false-positive reduction metric.

[Source](https://claude.com/customers/doppel)
