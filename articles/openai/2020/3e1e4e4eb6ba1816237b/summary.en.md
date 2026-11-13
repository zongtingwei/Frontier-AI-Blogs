---
article_id: 3e1e4e4eb6ba1816237b
source_content_hash: 3fd0dd66c241ab6fad96ca0e2a8e0fb4b0da103f4df1fd098bee2563e937385a
source_summary_hash: bbffeab2d97c6da3f4b8c0cbb46134b64f3fef5a6b8fff58f09e325c3547d8cf
generated_at: '2026-11-13T10:53:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Compared to 2012, it now takes 44 times less compute to train a neural
  network
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:58+00:00'
  input_hash: b6df353124900337a1c7a1d7cd110a045f8a8bf420ba8b700a4480d03ee3e0bb
---

# AI and Efficiency

The article measures algorithmic efficiency by the training compute needed to reach a fixed performance level, reporting that since 2012 the compute to reach AlexNet-level performance on ImageNet has halved roughly every 16 months, falling to about 1/44 of the original by the time of analysis. Citing efficiency gains in translation and games, the authors argue algorithmic progress should be evaluated alongside hardware advances, and announce the start of publicly tracking efficiency records for vision and translation.

## Practical use

It provides a fixed-performance basis for comparing the compute cost of models across eras, useful for designing efficiency benchmarks and analyzing research resource allocation.

## Evidence and limitations

The data cover only a few tasks and measurement points, count only the cost of optimized final training runs, and exclude total R&D cost; the authors explicitly do not guarantee the trend generalizes across tasks or continues long term.

[Source](https://openai.com/index/ai-and-efficiency)
