---
article_id: 8cf2968ba3b7370646f8
source_content_hash: 1eacd3ad8ccf97fd46d2e5b36ec779bdf7cf1f4cb1e32ed4dde963700c0172db
source_summary_hash: 775618772d3f0e5ca82c3ca91eac85e6193941fb5ae90b31ffe3fa559267f327
generated_at: '2026-11-16T11:07:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sparrow provides a plausible answer and supports it with evidence 78%
  of the time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:13+00:00'
  input_hash: 0ea3225cea381305d2bd4a26ae3a60639c722c045008b8c0ef46f5e3bf5e68ac
---

# Sparrow: training safer dialogue agents with human feedback

The blog introduces Sparrow, a DeepMind research dialogue agent that can search the internet via Google for evidence to inform answers, trained with reinforcement learning from human preference feedback, plus an initial rule set (e.g., no threatening statements, not claiming to be a person) and a separate rule-breaking model. Per study participants, Sparrow gave a plausible, evidence-supported answer 78% of the time on factual questions; under adversarial probing its rule-violation rate was 8%, while the original baseline dialogue model broke rules roughly 3x more often.

## Practical use

Demonstrates a training mechanism combining preference feedback and a rule model to constrain dialogue agent behaviour, useful as a reference for safety alignment research.

## Evidence and limitations

Sparrow is a research proof of concept that still hallucinates facts, goes off-topic, and breaks rules; the rule set is preliminary and the study covered only English, with other languages and cultural contexts unverified.

[Source](https://deepmind.google/blog/building-safer-dialogue-agents)
