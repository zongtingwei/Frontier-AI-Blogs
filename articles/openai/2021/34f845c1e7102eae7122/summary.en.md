---
article_id: 34f845c1e7102eae7122
source_content_hash: 339a2f5dd2557f94b19f5668eebf53b3cf102dddc8f21358c6a9d00d85aaf46f
source_summary_hash: 83713fec3761cce6b5643d2eb4f89b308673354f57310d6019cecb60c3bb3fa0
generated_at: '2026-11-13T10:50:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: To solve a new problem at test time, we generate 100 candidate solutions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: 119bafd1644f8c4dcae36c113621891f1b8b2d186c0b3e2bf30a19ed863543b9
---

# Solving math word problems

The research builds GSM8K, a dataset of about 8,500 grade-school math word problems typically requiring two to eight solution steps, and trains verifiers to judge the correctness of model-generated solutions. At test time the system generates 100 candidate solutions per problem and picks the highest-scoring one; OpenAI reported accuracy nearly twice that of directly fine-tuned GPT-3, and on the same test questions given to a small group of children aged 9-12 the system scored 55% versus 60% for the children.

## Practical use

Demonstrates a method combining multi-candidate generation with learned verifiers to improve multi-step reasoning, useful as a reference for generate-and-filter evaluation design.

## Evidence and limitations

The verifier is not a formal correctness proof, and effectiveness depends on sufficient training data and multiple samples. The child comparison group was small and not representative of general human performance, and extrapolating data-scale benefits was not directly tested.

[Source](https://openai.com/index/solving-math-word-problems)
