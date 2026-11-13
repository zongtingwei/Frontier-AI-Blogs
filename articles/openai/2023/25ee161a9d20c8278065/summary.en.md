---
article_id: 25ee161a9d20c8278065
source_content_hash: 391ebcf3ca0fb133853e0d7f9d8b0b98b80c335c0114957d81bdff023558f89c
source_summary_hash: 8644f4a40fe641eda34bdf7ff02d8559392e3a7347c0c7e152f6bbd7e7e17bc7
generated_at: '2026-11-13T15:45:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Both of these summaries concur with manual analysis of the data, and
  demonstrate
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 9dca800703ac8ab3249c9e85c110d54952e013e7ef6194915469a8d851ac1d92
---

# Opportunities and Risks of Using LLMs to Support Large-Scale Public Deliberation with Polis

Using primarily a 2018 Polis public discussion involving about 2,000 people in Bowling Green, Kentucky, the report explores how the Claude model available at the time could combine comments and voting statistics to classify topics, summarize group views, generate consensus statements, and predict votes, adding language analysis to Polis's existing identification of opinion groups through principal component analysis of the voting matrix and K-means clustering. Experiments with an approximately 8K context use batching and merging to produce two-level topics and summaries broadly consistent with manual analysis, though some statements fail to specify which side a group supports; experiments with a 100K context include all comments and group voting data at once and reportedly produce more detailed summaries that better explain positions, while vote prediction with a 170B model without fine-tuning or RLHF, using up to the 30 most recent votes, yields nearly perfect statistical calibration and confidence of at least 90% in most cases, which does not mean 90% overall accuracy. A bias test asking Claude to cast its own votes finds its responses closer to socially progressive groups, leading the report to emphasize participant feedback, human review, and distinguishing observed from inferred vote counts; whether real people support generated consensus statements remains unverified, and the report opposes replacing actual public participation with simulated participants.

## Practical use

The report offers methods for comment classification, group summaries, and omission checks on public-consultation platforms, and shows how actual voting distributions can reveal model bias. Its comparison of summary detail across context lengths can inform experiments comparing batched synthesis with full-context analysis.

## Evidence and limitations

Evidence comes mainly from a pilot involving one local discussion, with largely qualitative topic and summary evaluations, no rigorous test of topic stability, and no measurement of staff time saved or real deliberative outcomes. Experiments use an internal API that returns probabilities, limiting code sharing and reproducibility; vote calibration may not generalize to other populations, and generated consensus statements and several facilitation, moderation, and comment-distribution proposals still require field validation.

[Source](https://arxiv.org/pdf/2306.11932)
