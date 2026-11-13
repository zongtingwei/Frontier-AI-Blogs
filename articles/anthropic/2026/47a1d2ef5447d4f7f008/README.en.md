# How Carta Healthcare gets AI to reason like a clinical abstractor

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-08

The article describes how Carta Healthcare's Lighthouse platform uses Claude to convert medical records into registry data, focusing on organizing documents per field, time boundaries and evidence priority, with expert abstractors reviewing evidence and giving prompt feedback. The company reported that in a health system covering 14 hospitals, the platform processes over 22,000 surgical cases per year with 98–99 percent inter-rater agreement.

## Practical use

An engineering reference for medical data extraction: build context around the question, design fine-grained per-field evaluations, and keep evidence display and professional correction loops.

## Evidence and limitations

The 98–99 percent refers to company-reported inter-rater agreement, not independent ground-truth accuracy across all fields, and certainly not diagnostic accuracy or clinical efficacy. Results come from one specific deployment with limited evaluation methodology and no comparison data.

[Source](https://claude.com/resources/articles/carta-healthcare-clinical-abstractor)
