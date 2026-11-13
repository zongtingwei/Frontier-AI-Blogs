# Developing nuclear safeguards for AI

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-21

Anthropic, working with the US National Nuclear Security Administration and DOE national laboratories, built classifiers using expert-provided risk indicators to distinguish nuclear-weapons-related risk conversations from normal nuclear energy, medical, and policy discussions. Officially reported figures from preliminary synthetic-data testing show a 94.8% detection rate, 96.2% overall accuracy, and no false positives. At the time the system was experimentally monitoring some Claude traffic; false positives still occurred on real conversations, and layered summaries providing cross-conversation context could correct some judgments.

## Practical use

A reference for safety monitoring in sensitive domains: jointly validate using shareable expert indicators and synthetic data, then refine judgments with cross-conversation context.

## Evidence and limitations

The quantitative figures come from preliminary synthetic testing and do not represent real-traffic performance. Deployed effectiveness is mainly illustrated by examples; detected risk content included internal red-teaming and does not mean real proliferation has been prevented.

[Source](https://www.anthropic.com/research/nuclear-safeguards-for-ai)
