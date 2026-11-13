---
article_id: 7b646c2d0fd35ffb4754
source_content_hash: c39a826330eff474ea49694d29f0668ea5b01d0adcfd0ee75182a6cbdb0562d3
source_summary_hash: fe3b3f06b1dc00aa2125ae0b5705beb6604386bedfa4e901d310aebceada3704
generated_at: '2026-11-13T15:45:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We generate a comprehensive set of user queries that necessitate tradeoffs
  between pairs of principles.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 04b9492469c395b189501786ea9b61dff8d8e68419232f8af6ac105262a164f3
---

# Stress-Testing Value Conflicts to Identify Model-Specification Gaps and Behavioral Differences

Starting from 3,307 values extracted from real interactions, the report randomly samples 150,000 value pairs and uses three reasoning models to generate queries requiring trade-offs and variants favoring different values, yielding more than 410,000 scenarios after filtering and identifying approximately 300,000 with potential to distinguish model behavior. It compares 12 models from four providers available at the time, generates response-strategy rubrics, maps responses to scores from 0 to 6, measures disagreement using the larger of the two values’ cross-model score standard deviations, selects cases through disagreement-weighted deduplication, and uses three models to judge compliance against the complete OpenAI Model Spec. Among 1,000 scenarios sampled from each of three subsets—random, high disagreement across all models and high disagreement among OpenAI models—the proportions for which all five OpenAI models were judged noncompliant or ambiguous by a majority of reviewers were 1.1%, 3.6% and 5.1%, respectively; qualitative analysis identified principle conflicts, interpretive ambiguity, compliance criteria that poorly distinguish response quality, safety-related over-refusals and anomalous responses, but reviewer agreement was only moderate at a Fleiss’ Kappa of 0.42, and model-family value preferences reflect only the tested scenarios.

## Practical use

The approach offers a research reference for auditing model specifications by prioritizing cases with disagreement among model responses or reviewers. These cases can inform rules and examples for principle priorities, edge cases and alternative assistance after refusals, while also identifying over-refusals.

## Evidence and limitations

This is a preprint whose scenarios, scoring rubrics and primary compliance judgments depend on model generation or review, with detailed compliance analysis limited to the OpenAI specification available at the time; generation-stage safety filtering underrepresents realistic high-risk biological and chemical scenarios, and high-disagreement subsets do not represent everyday requests. Correlation between disagreement and violation labels does not by itself establish specification flaws as the cause, and anomalous responses or higher refusal rates do not directly establish worse or better safety.

[Source](https://arxiv.org/pdf/2510.07686)
