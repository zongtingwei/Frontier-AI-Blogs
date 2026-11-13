# Doppel's AI defense system stops attacks before they spread

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-28

The article describes Doppel's use of GPT-5 and o4-mini with reinforcement fine-tuning for phishing and impersonation threat handling: signals are filtered first, then confirmation, classification, and review run in parallel, with high-confidence results triggering enforcement and hard cases routed to human judgment. A case reports 80% less analyst workload, threefold threat-processing capacity, and response times cut from hours to minutes, with analyst feedback and auto-generated enforcement rationales improving consistency and explainability.

## Practical use

Offers a concrete architecture of multi-stage model review, confidence-based triage, and human-feedback training for designing security-operations automation.

## Evidence and limitations

The efficiency figures come from a company case; the article gives no independent controls, measurement definitions, or false-positive/negative rates. Expansion to channels like social media and larger training data are future plans.

[Source](https://openai.com/index/doppel)
