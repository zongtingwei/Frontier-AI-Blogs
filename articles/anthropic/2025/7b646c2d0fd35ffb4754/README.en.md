# Stress-Testing Value Conflicts to Identify Model-Specification Gaps and Behavioral Differences

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/3249354c1579c2bc1b39780a4939377dda1f437095eddfba7bf056adb8812c36.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-10-23

Starting from 3,307 values extracted from real interactions, the report randomly samples 150,000 value pairs and uses three reasoning models to generate queries requiring trade-offs and variants favoring different values, yielding more than 410,000 scenarios after filtering and identifying approximately 300,000 with potential to distinguish model behavior. It compares 12 models from four providers available at the time, generates response-strategy rubrics, maps responses to scores from 0 to 6, measures disagreement using the larger of the two values’ cross-model score standard deviations, selects cases through disagreement-weighted deduplication, and uses three models to judge compliance against the complete OpenAI Model Spec. Among 1,000 scenarios sampled from each of three subsets—random, high disagreement across all models and high disagreement among OpenAI models—the proportions for which all five OpenAI models were judged noncompliant or ambiguous by a majority of reviewers were 1.1%, 3.6% and 5.1%, respectively; qualitative analysis identified principle conflicts, interpretive ambiguity, compliance criteria that poorly distinguish response quality, safety-related over-refusals and anomalous responses, but reviewer agreement was only moderate at a Fleiss’ Kappa of 0.42, and model-family value preferences reflect only the tested scenarios.

## Practical use

The approach offers a research reference for auditing model specifications by prioritizing cases with disagreement among model responses or reviewers. These cases can inform rules and examples for principle priorities, edge cases and alternative assistance after refusals, while also identifying over-refusals.

## Evidence and limitations

This is a preprint whose scenarios, scoring rubrics and primary compliance judgments depend on model generation or review, with detailed compliance analysis limited to the OpenAI specification available at the time; generation-stage safety filtering underrepresents realistic high-risk biological and chemical scenarios, and high-disagreement subsets do not represent everyday requests. Correlation between disagreement and violation labels does not by itself establish specification flaws as the cause, and anomalous responses or higher refusal rates do not directly establish worse or better safety.

[Source](https://arxiv.org/pdf/2510.07686)
