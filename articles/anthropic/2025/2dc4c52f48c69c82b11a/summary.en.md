---
article_id: 2dc4c52f48c69c82b11a
source_content_hash: 5c8daaf5e8ea1b1b15454c9067ce07dddb7945d407b0dc70e127bcf1255b5388
source_summary_hash: da8ade2473ebac88428bdf13c7ff891ef7f1bc397a9e27b723b4c54241a4159f
generated_at: '2026-12-14T12:42:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our latest models perform substantially better on this evaluation than
  our previous releases
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:11+00:00'
  input_hash: 0d2faf8a05a2589f20dfaa0c74c66abc9024bca231b9b3327581c4bc8c789cac
---

# Protecting the wellbeing of our users

An Anthropic blog post describes Safeguards team measures for user mental health. Claude is trained via system prompts and reinforcement learning to respond empathetically to suicidal and self-harm topics and direct users to professional help; classifiers deployed on Claude.ai detect relevant conversations and display a banner with crisis resources from ThroughLine covering over 170 countries. Anthropic reports Opus 4.5 appropriately responds to 98.6% of high-risk single-turn requests, 86% in multi-turn scenarios, and 91% in stress tests continuing old conversations; sycophancy evaluations show the new model significantly outperforms Opus 4.1, with the Petri auditing tool open-sourced. The post also notes Claude.ai requires users to be at least 18 years old.

## Practical use

Shows how an AI product trains for sensitive mental-health conversations, deploys product interventions (classifiers and resource banners), and designs evaluations including single-turn, multi-turn, and prefill stress tests with concrete results. Petri is an open-source sycophancy auditing tool usable for cross-model comparison.

## Evidence and limitations

The figures are Anthropic's self-reported evaluation results, using synthetic prompts or anonymized real conversations, and some evaluations ran without system prompts. Prefill tests measure correction from old-model conversations rather than performance on new conversations, and company-described measures should not be equated with third-party verification.

[Source](https://www.anthropic.com/news/protecting-well-being-of-users)
