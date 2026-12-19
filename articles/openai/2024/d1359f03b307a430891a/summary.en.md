---
article_id: d1359f03b307a430891a
source_content_hash: 2ed4e3b68f9a6f217a2821a00991240b87130b1a9c8930994281bd7464a46417
source_summary_hash: c26792a1a499b8f6f3fab306c16fc86bce585cb0148ec6fbb8883e8e7ca4a308
generated_at: '2026-12-19T06:35:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a new large language model trained with reinforcement learning to perform
  complex reasoning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:20+00:00'
  input_hash: e29a6e06ec1e0c040b6887fe7a8bfff3c3b7112d7c95d0199a81a09ee31f7d29
---

# Learning to Reason with LLMs

The blog introduces OpenAI o1, trained with large-scale reinforcement learning to produce an internal chain of thought before answering. OpenAI reports that o1 reaches the 89th percentile on Codeforces competitive programming, solves on average 74% of problems in a single sample of AIME 2024, and exceeds hired PhD-level expert performance on GPQA diamond. Performance improves smoothly with increased training-time and test-time compute.

## Practical use

Useful for understanding the evaluation gap between reasoning models and GPT-4o, the chain-of-thought reinforcement learning training approach, and the IOI coding evaluation based on test-time selection strategies—suitable as a reference for comparing model reasoning ability and designing safety evaluations.

## Evidence and limitations

The figures are OpenAI's self-reported evaluation results; o1-preview is an early version released in September 2024 that OpenAI has announced it will retire from the API. The PhD comparison covers only part of the GPQA questions and does not mean o1 comprehensively exceeds PhD capabilities; o1 underperforms GPT-4o on some natural-language tasks, and the raw chain of thought is not shown to users, only a summary.

[Source](https://openai.com/index/learning-to-reason-with-llms)
