# Clio: A system for privacy-preserving insights into real-world AI use

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-12

The post introduces Anthropic's Clio (Claude insights and observations), an automated tool that analyzes real-world usage patterns on claude.ai while protecting privacy. It works through four Claude-driven steps: extracting conversation features, semantic clustering, generating cluster descriptions, and building a hierarchy. Analysis of 1 million conversations found web and mobile app development tasks exceed 10% of usage, teaching-related tasks over 7%, and business strategy and operations nearly 6%. Anthropic also reports using Clio to support Trust and Safety work, including discovering coordinated abuse account networks, identifying false positives and negatives, and monitoring emerging risks during high-stakes events such as the 2024 US election and before the computer use feature launch.

## Practical use

Shows how to do privacy-preserving automated clustering analysis at scale on conversation data (anonymization, aggregation, minimum frequency thresholds), and how a vendor uses such a tool to supplement safety monitoring and policy enforcement. Useful reference for designing similar user behavior analytics or content moderation systems.

## Evidence and limitations

Data comes only from claude.ai Free and Pro users, so usage may differ from other AI systems. Privacy protection rests on official testing, and the blog acknowledges possible uncovered privacy leakage risks; the system was still being rolled out and is explicitly not used for automated enforcement actions.

[Source](https://www.anthropic.com/research/clio)
