---
article_id: 8b4a0f42603562f1f3fe
source_content_hash: 8fc57c11e357ee3f8e6bc3444d0ddf801fef5e3a4de257ac6c2a0fd01bc338f1
source_summary_hash: cbf239c558e7fce1b19905ebf99513c75d149d78ece088da9d749eed5b4489f9
generated_at: '2026-11-13T10:50:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We then looked at the queries with the highest risk probabilities
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: e2696c3b3fa7c1e41187fe5e5a6a3069c6e4a03b88c40dac33ac100902b2062d
---

# Forecasting rare language model behaviors

The article presents a method for extrapolating large-scale query risks from limited evaluations: first estimate the probability of prompts eliciting harmful responses, then use a power-law relationship between the high-risk tail and query count to predict worst-case risk at larger scales. The research reports that in dangerous-information tests, 86% of predictions fell within one order of magnitude of measured risk; it also shows lower prediction error on multiple-choice mismatched-behavior tasks and usefulness for allocating automated red-teaming budgets.

## Practical use

Provides research guidance for pre-deployment assessment of rare risks and for budgeting red-teaming compute, addressing the problem that limited-sample testing easily misses low-probability behaviors.

## Evidence and limitations

Results depend on the tested scenarios and the extrapolation law; an order-of-magnitude error margin remains wide, and multiple-choice behavioral preferences cannot be equated to real agent actions or catastrophe probabilities.

[Source](https://www.anthropic.com/research/forecasting-rare-behaviors)
