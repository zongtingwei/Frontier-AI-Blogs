---
article_id: c9597f98eaf594eb83c0
source_content_hash: 69f2f6abced9d216308e38da1ab4785270352f27b499aba3c1e094b42e2135d5
source_summary_hash: 9e2e24d7b3a3b46e8e3c8fd6e07f925f16437a1ed65279b6cc3503c5e5c96fad
generated_at: '2026-11-16T11:06:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 14 years of time-stamped news articles
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:32+00:00'
  input_hash: 58f672d43a0184563b70a31c6e6a91243b14e068a71e43ee321c1ad9e9bf4dcc
---

# Dynamic Language Understanding: Adapting to New Knowledge in Parametric and Semi-Parametric Models

This DeepMind blog post describes two works: the StreamingQA benchmark, built on 14 years of time-stamped news articles with human-written and automatically generated questions, studies how parametric and retrieval-augmented semi-parametric QA models adapt to new knowledge. Results show parametric models can be updated without full retraining while avoiding catastrophic forgetting; semi-parametric models adapt rapidly by adding new articles to the retrieval space, but models with outdated underlying LMs underperform those with retrained LMs. A second work combines a few-shot prompted large language model with Google Search for open-domain QA, without finetuning or extra parameters, and web-conditioned LMs surpass closed-book models of similar or even larger size on open-domain QA.

## Practical use

Provides a new benchmark and method ideas for evaluating temporal generalization and knowledge updating: StreamingQA suits testing QA models' adaptation over time, and the few-shot-plus-retrieval recipe can be applied to many LMs without finetuning.

## Evidence and limitations

Conclusions are based on news corpora and the model setups of the time; the few-shot retrieval approach depends on Google Search quality and reflects results reported at blog time; findings such as outdated models performing worse apply to the tested architectures and should be extrapolated cautiously.

[Source](https://deepmind.google/blog/dynamic-language-understanding-adaptation-to-new-knowledge-in-parametric-and-semi-parametric-models)
