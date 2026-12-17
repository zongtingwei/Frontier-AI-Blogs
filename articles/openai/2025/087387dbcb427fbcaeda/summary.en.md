---
article_id: 087387dbcb427fbcaeda
source_content_hash: 44080206195de0feda30b43ab7d6a7cadda5fc24965f543a2d13887c6232d1c8
source_summary_hash: b788bb95dc21d17f7548678de5c56a9e5871d3cab0eb0bef393dbdcf58f0947a
generated_at: '2026-12-17T05:41:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We worked with more than 170 mental health experts to help ChatGPT
  more reliably recognize signs of distress
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:36+00:00'
  input_hash: b4279fce8bf124e829a7c92b0599af006710b198d5d284f21a9b95954091d0d3
---

# Strengthening ChatGPT's responses in sensitive conversations

OpenAI worked with more than 170 mental health experts on a five-step process—defining a taxonomy, offline evaluations, post-training, and product interventions—to improve ChatGPT's recognition and handling of three sensitive conversation types: psychological crisis, self-harm/suicide, and emotional dependence. The company reports non-compliant response rates fell 65–80% in production traffic (65% for mania/psychosis and self-harm/suicide, ~80% for emotional dependence), and expert raters found the new GPT-5 produced 39–52% fewer inappropriate responses than GPT-4o across categories. OpenAI estimates such extreme conversations are rare, with roughly 0.07% of weekly active users showing suspected psychotic or manic emergencies.

## Practical use

Useful for understanding AI product safety evaluation in mental health, including combining offline adversarial testing with production-traffic measurement for rare events, expert rating with 71–77% inter-rater agreement, and adding dimensions like emotional dependence to baseline safety tests.

## Evidence and limitations

Prevalence estimates are based on OpenAI's self-reported preliminary analysis, and the taxonomy and measurement methods are still being refined, so numbers may change substantially. Evaluation cases were deliberately difficult scenarios, error rates do not reflect average production traffic, and all improvements are company-reported rather than independent clinical outcomes.

[Source](https://openai.com/index/strengthening-chatgpt-responses-in-sensitive-conversations)
