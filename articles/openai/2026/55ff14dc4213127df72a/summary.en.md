---
article_id: 55ff14dc4213127df72a
source_content_hash: 9fc86156c549f17ee2099f130fbb93271f71b4ea4ef90d5cb1540bfb014d4c51
source_summary_hash: a01a134802e26898b8c728880be6b3e0c8bbd3688d63ecc860f234bba57d8518
generated_at: '2026-11-13T10:42:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Every engineering decision had to balance all three at once.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:45+00:00'
  input_hash: df5037f4d2b2c6bc66685e1fd8c5f926401bd13e15f104a3bc9abf2215d25174
---

# JioStar's chief architect on AI discovery at 500M-user scale

The interview describes how JioStar, on a platform serving more than 500 million consumers, took roughly eight weeks to integrate an OpenAI API-based conversational assistant for video and cricket-statistics discovery into JioHotstar, covering more than fifteen languages. The chief architect stresses the joint trade-offs among accuracy, latency, and cost, and shares experience with domain experts participating in evaluation, dividing work between model generation and verification, setting scope guardrails, and monitoring in production, arguing value should be judged by actual business results rather than the amount of code generated.

## Practical use

Useful for large-scale consumer app teams, especially on scoping multilingual voice retrieval, expert-seeded evaluation sets, verifying the model's own reliability, and closing online feedback loops.

## Evidence and limitations

This is an architect interview with no disclosed assistant user counts, accuracy, latency, or cost measurements; the platform's total users and sports-streaming concurrency cannot be taken as the assistant's usage scale or validation.

[Source](https://openai.com/index/jiostar-vijay-seshadri)
