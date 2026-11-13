---
article_id: c3a08c57269d6a101252
source_content_hash: 64a844205c6de26e4aee79cf2de29292bb3ecab409db3da2319a117b3278fb68
source_summary_hash: 7c1ac0fb003db84c75a7261c5885dafdf656442b97b72146f875cc508663d2fb
generated_at: '2026-11-13T10:50:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We establish human baselines for each competition using Kaggle's publicly
  available leaderboards.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 4030af63b09ecb672d0c4a6e4ad586c159e156bad16dfd2a53dbe99bec1887e8
---

# MLE-bench: A Benchmark for Machine Learning Engineering Agents

The article introduces MLE-bench, which curates 75 machine learning engineering competitions from Kaggle covering data preparation, model training, and experiment execution, and uses public leaderboards to establish human baselines. In OpenAI's tests, the best-performing combination, o1-preview with the AIDE framework, achieved at least bronze-medal level on 16.9% of competitions; the study also examines resource scaling and pretraining data contamination, and the benchmark code is open.

## Practical use

Provides a unified task suite and human performance references for comparing agents' ability to complete machine learning engineering tasks.

## Evidence and limitations

Results correspond to a specific model and agent framework combination and do not represent general R&D capability or standalone model performance; the overview gives no specific conclusions from the resource-scaling and contamination analyses.

[Source](https://openai.com/index/mle-bench)
