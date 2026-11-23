---
article_id: 1a10f1676d46fc01a909
source_content_hash: e72fdba738145031985f629b94e5c5de5cca515c2abbe307461fad94f48d95b3
source_summary_hash: d0af513c9692a095c1ef0c5c3ffaee287f52a995dbb32f5cc53a51588eafa208
generated_at: '2026-11-23T05:42:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: I argue for establishing perplexity (or, equivalently, cross-entropy
  loss) as a metric
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-23T05:42:57+00:00'
  input_hash: f811c631d312149277d6331eba54ce59bc95c58aba89fa38c9aee5b1d09706a6
---

# Perplexity and Intelligence

An OpenAI blog post argues that modern AI development is essentially training compressors/predictors on large corpora, and proposes perplexity (cross-entropy loss) as a shared metric for cross-lab model comparison and common safety standards. It discloses internal pretraining figures: GPT-3.5 at roughly 0.99 log-perplexity and GPT-4 at about 0.91, with capability jumps in cybersecurity and math below 0.8, breakthrough math results starting around 0.76, and the authors' speculation that the 0.68-0.7 range may bring new transformative capabilities, alongside a proposal for industry-wide development ceilings based on perplexity.

## Practical use

Helps readers understand OpenAI's official view on pretraining progress, emergent capabilities, and its AI-safety speed-limit framework, including the four limitations it lists for perplexity as a shared metric: difficulty of direct cross-lab comparison, disconnect from specific tasks, failure to reflect progress beyond pretraining such as chain-of-thought, and unknown entropy floors inherent in the data.

## Evidence and limitations

The figures come from OpenAI's internal datasets, and its claimed capability thresholds plus the speculation about pretraining breakthroughs before 2027 are the authors' opinions, not established causation. The post itself notes these capabilities cannot be predicted in advance from a perplexity threshold.

[Source](https://openai.com/index/perplexity-and-intelligence)
