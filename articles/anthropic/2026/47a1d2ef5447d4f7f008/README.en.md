# How Carta Healthcare gets AI to reason like a clinical abstractor

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-08

Carta Healthcare's Lighthouse platform uses Claude (via Amazon Bedrock) to convert medical records into registry data. Its key lesson is context engineering: assembling the right documents, time windows, and priorities for each data point at runtime, such as anchoring a pre-surgical glucose reading to the surgery start time. After early NLP approaches failed to reproduce clinical judgment, the switch to LLMs enabled processing of over 22,000 surgical cases per year at a large health system, with 98-99% inter-rater reliability.

## Practical use

Offers a reference for teams building medical document extraction or similar production AI systems: designing context construction, building fine-grained evaluations that localize errors, and letting clinical experts iterate by editing prompts, cutting per-registry rollout time from months to about a week.

## Evidence and limitations

The data are vendor-reported and from an official customer case; the 98-99% figure is inter-rater reliability in a specific surgical case scenario and does not generalize to other clinical tasks or hospitals. As a vendor-published use case, it lacks independent verification.

[Source](https://claude.com/resources/articles/carta-healthcare-clinical-abstractor)
