---
article_id: 265c6a0134aba9b6d5ff
source_content_hash: 1f4794870e4111cfd6ec27b560a951c42cd1c3f7129b24d701681d12ca4a2aae
source_summary_hash: 3edcce33c0453479508b7467384076fe09582da6967a56501d5e90df448024d6
generated_at: '2026-11-13T10:47:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Together, these two features of the harness—discarding reasoning and
  rolling truncation—helped explain
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: 42c38ce08d292bc1fa876dd68f62aa1b0ea285c73ca4c984b28cd746656faec1
---

# How enabling two settings tripled our scores on the ARC-AGI-3 benchmark

The article analyzes why GPT-5.6 Sol scored low on ARC-AGI-3, finding the official general harness discards private reasoning and removes earlier records via rolling truncation, hindering continual learning. Switching to the Responses API harness that preserves reasoning and compresses context raised public task set scores from 13.3% to 38.3% while cutting output token usage to about one-sixth. Results underscore that agent benchmark scores reflect both model capability and harness, context management, and API settings.

## Practical use

Useful for debugging repeated reasoning and memory loss in long tasks, and a reminder for benchmark designers to clearly disclose context-retention policies and harness configurations.

## Evidence and limitations

The gains come from official experiments on the public task set and cannot be conflated with a separate 7.8% score mentioned elsewhere; the metric is relative human action efficiency, not simple pass rates. The two implementations also used different units for context thresholds, and conclusions do not automatically generalize to other models or tasks.

[Source](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores)
