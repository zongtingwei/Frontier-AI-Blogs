# Developing nuclear safeguards for AI

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-21

Anthropic partnered with the US Department of Energy's National Nuclear Security Administration (NNSA) to build a classifier, based on an NNSA-provided list of nuclear risk indicators, that distinguishes suspicious conversations about nuclear weapons development from benign discussions of nuclear energy, medicine, and policy. In preliminary tests on synthetic data, it detected 94.8% of nuclear weapons queries with zero false positives and roughly 96.2% overall label accuracy. It has been deployed as an experimental component in misuse monitoring for some Claude traffic, with tools like hierarchical summarization used to reduce false positives on current-events discussions.

## Practical use

Shows how governments and private AI companies collaborate on misuse monitoring in sensitive domains, including synthetic-data validation under information-sharing constraints, classifier design, and post-deployment fixes for distribution gaps between synthetic and real traffic — useful reference for designing AI safety monitoring and cross-sector collaboration.

## Evidence and limitations

The 94.8% detection and 96.2% accuracy figures come from synthetic test data, not formal evaluation on real user traffic; deployed performance is self-reported without quantitative metrics, and some false positives required auxiliary tools like hierarchical summarization to resolve. The classifier monitors only a subset of traffic and is an experimental deployment, so reported effectiveness rests on official claims.

[Source](https://www.anthropic.com/research/nuclear-safeguards-for-ai)
