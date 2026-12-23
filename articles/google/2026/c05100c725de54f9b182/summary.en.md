---
article_id: c05100c725de54f9b182
source_content_hash: 54473e01184d6ae2653a1fd094f967de842b4c61e92580d3c928e07792d03620
source_summary_hash: f55a9cecc6a169f17e91c9baeabb7e612619a1f4c798bd2dce070032aaf73d68
generated_at: '2026-12-23T01:40:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: At its default thinking setting, Helium matches Hydrogen's top intelligence
  score while using more than 40% fewer output tokens.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:52+00:00'
  input_hash: bfed5947cde7000bb811b9751ba040011a95ed6e7351313a2f702ab060d8b51f
---

# How we got Gemini back to the frontier

A Google DeepMind Q&A with Gemini post-training lead Melvin Johnson covers how the team rebuilt coding and agentic data, post-training approaches, and evaluation pipelines from scratch, using fast iteration on small models (Flash 3.5 to 3.8) to inform the new base model. Model behavior is treated as an engineering problem: Neon reduced underserved requests by 43% and overreach by 13% versus Carbon, and Helium matches Hydrogen's top intelligence score at the default thinking setting with over 40% fewer output tokens, with internal coding tests estimating 20–30% lower cost and 40% fewer reverted edits. Over 100,000 Google engineers use agent-first workflows providing daily blind-test feedback.

## Practical use

Offers concrete Google practices for post-training iteration, agentic behavior metrics (underserving, overreach, honesty), and layered safety guardrails (sandbox permission boundaries, monitoring rules for chain-of-thought that neither penalize nor optimize), useful as a practical reference for building reliable agents.

## Evidence and limitations

All figures (e.g., 43%, 40%, 0.09% misaligned action rate, 99.2% honesty pass rate) are Google self-reported or internal evaluation results, not independently verified; efficiency and cost figures are estimates. Process descriptions are company accounts, and RSI-related work notes full researcher supervision rather than autonomous agent development.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson)
