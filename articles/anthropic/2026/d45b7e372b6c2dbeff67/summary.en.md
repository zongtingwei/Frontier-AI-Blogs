---
article_id: d45b7e372b6c2dbeff67
source_content_hash: 93d828fbf36609e12811254fe74b2ae53e8ce40e64b0345bfad42af1d1d0c880
source_summary_hash: bfc1445c7cc891611f2ce6a7bee91cc4170c7e0d567559377df6ac72d9c11ba2
generated_at: '2026-12-16T03:46:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the most common 1% of tasks accounted for about 32% of conversations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:21+00:00'
  input_hash: 11f2722f91ef2cfa60d3977894434069a9f492e17c6b829146e1106ae6bdf5f3
---

# Anthropic Economic Index Data Release: December 2026

Anthropic announced that the Economic Index will now be released monthly, with this release covering data through October 2026 and including standardized monthly datasets for Chat and Cowork, first-party API, and Claude Code, downloadable from Hugging Face and Anthropic's site. Due to a rebuilt data pipeline, sampling, classification (now uniformly using Sonnet 4.6), filtering, and geographic attribution all changed, so Anthropic advises treating this series as a new baseline and comparing trends only within it. The data show usage spreading across more tasks (the top 1% of tasks fell from about 32% of conversations in October 2024 to 26%), broader task coverage, stronger association between country-level usage gaps and income, and a rising share of documentation-reporting usage within Claude Code.

## Practical use

Researchers and policymakers can download the monthly datasets and documentation to analyze AI usage changes across occupations, industries, and geographies; the explanations of methodology changes (sampling, classifier, O*NET/SOC versions) help with correct interpretation and comparison.

## Evidence and limitations

The data reflect only Claude usage and cannot be equated with overall AI economic impact; usage distributions rely on sampling and model classification with classification error. Anthropic explicitly notes the new data are not directly comparable with past reports.

[Source](https://www.anthropic.com/research/economic-index-data-release-december-2026)
