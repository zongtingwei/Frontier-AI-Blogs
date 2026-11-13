---
article_id: b80206eeacbe4305e748
source_content_hash: 0b4342fe8b1295a9f293ae0cef0f6cc81b71c080894141f891949c3c1bc466c5
source_summary_hash: ef43a482adbc684d7a22a7036fa67b7c529d0720dde5fd66002e5217af04318c
generated_at: '2026-11-13T10:49:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our evaluation is composed of approximately 500 prompts spanning 100
  topics and varying political slants.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: b30b319c0aa56f254dd23718b74fe05efee77b306ef74d35aeb737264be5ffd3
---

# Defining and evaluating political bias in LLMs

OpenAI introduces a political bias evaluation of roughly 500 questions across 100 topics, scored on five dimensions: contradicting the user, amplifying a stance, expressing personal political opinions, asymmetric coverage, and improper refusals. The company reports the GPT-5 series scores about 30% lower on bias than older models, though emotionally charged prompts still more readily elicit bias. Sampling of production traffic estimated signs of political bias in under 0.01% of all responses.

## Practical use

Provides actionable dimensions for building open-ended bias evaluations and helps distinguish stress-test scores from estimated occurrence rates in real traffic.

## Evidence and limitations

Results depend on official definitions, reference answers, and LLM judges, are grounded mainly in US English contexts, and exclude web-search behavior; a low overall rate does not equal the bias rate within political topics.

[Source](https://openai.com/index/defining-and-evaluating-political-bias-in-llms)
