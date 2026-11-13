---
article_id: 3d7b9aab56c8f4fe22c0
source_content_hash: c80baa09b5d26d6260a74ee432146f2815a801ca928de02645d61a1b164127ba
source_summary_hash: d67e30d8495c19e8b4c511e01924cd9eca3f3c759f77c8275f5e1228b50fbac9
generated_at: '2026-11-13T10:42:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each conversation was reviewed by at least three experts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: 0de076d40db7ada5f83561c8dff0bbf1b2f718eb56cbc56fe294b4189ce127e7
---

# Introducing MentalHealthBench

The article introduces MentalHealthBench, an open benchmark developed with more than 80 licensed mental health experts from 22 countries, using synthetic conversations that cover everyday distress, high-severity situations, and emergencies. Each conversation was reviewed by at least three experts, with consensus-weighted criteria retained, and GPT-5.6 Sol then auto-scores behaviors such as safety, asking about context, respecting autonomy, and giving actionable advice. A separate user evaluation study supplements the comparison of support preferences.

## Practical use

Offers researchers a reference for building finer-grained mental health conversation evaluations, identifying gaps in model behavior, and comparing expert and user preferences.

## Evidence and limitations

The benchmark measures response quality in synthetic scenarios, not clinical efficacy or long-term wellbeing. Automated scoring and expert consensus have limits, scenario proportions do not reflect real usage frequency, and the teen testing did not cover all protection mechanisms across products.

[Source](https://openai.com/index/introducing-mentalhealthbench)
