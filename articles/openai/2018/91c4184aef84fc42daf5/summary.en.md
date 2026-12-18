---
article_id: 91c4184aef84fc42daf5
source_content_hash: 3c9333241bfae298d7e62313d4d759aeb7b0b8869018bee460a7b55a0e9ce79d
source_summary_hash: 6a955f386583d797b1587b438512f58e4b7d98d91d67c0f53dd19de23f2136e5
generated_at: '2026-12-18T01:59:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: state-of-the-art results on a suite of diverse language tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:33+00:00'
  input_hash: 6267bed02e859f90f8a66132a32963581080178717c0cfaf1e38d5423b352017
---

# Improving language understanding with unsupervised learning

OpenAI describes a two-stage GPT-style system: unsupervised pretraining on large text corpora with a language modeling objective, followed by fine-tuning on smaller supervised datasets. It achieved then-best results on SNLI, MNLI, RACE, ROCStories, COPA, GLUE and more—e.g., GLUE from 68.9 to 72.8, COPA from 71.2 to 78.6, with large record gains on COPA, RACE, and ROCStories—and reported zero-shot transfer plus sentiment analysis (~80% accuracy on the Stanford Sentiment Treebank). Pretraining took about a month on 8 GPUs.

## Practical use

Explains the concrete combination of Transformers with unsupervised pretraining, gives quantified benchmark results of the time, and lists limitations such as compute cost and fragile generalization—a useful reference for studying the approach.

## Evidence and limitations

Results are officially reported benchmark scores from the time, reflecting evaluation performance rather than real-world use. Tasks like RTE (56.0) did not beat the then-best; zero-shot QA fell below simple baselines; and the post itself notes biases learned from text and fragile generalization.

[Source](https://openai.com/index/language-unsupervised)
