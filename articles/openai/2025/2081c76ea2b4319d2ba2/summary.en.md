---
article_id: 2081c76ea2b4319d2ba2
source_content_hash: ba0ec1a8cfc82d7f92272c5cef13c3c144a427cdf1e7b7d44f65ea55e7641dfb
source_summary_hash: 8c7fbfecde16926952383398ca13f552c56d9b91447b64eb20c3958af6d9c348
generated_at: '2026-11-13T10:49:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The developer always decides what policy to use, so responses are more
  relevant
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: 5e4a8807b3e1cd05f572316d185aeda5725ead496a79d90cc11f9d37c68a9347
---

# Introducing gpt-oss-safeguard

The article introduces gpt-oss-safeguard-120b and 20b, released at the time as research previews under Apache 2.0, which can read developer-provided policies at inference time to classify messages, responses, or full conversations with stated reasons. In official evaluations, both models outperformed gpt-5-thinking on simultaneous multi-policy judgment tasks but slightly underperformed it and the internal Safety Reasoner on ToxicChat, reflecting a trade-off between policy flexibility and compute cost.

## Practical use

Useful as a reference for the policy-plus-content classification design, especially for moderation workflows with frequently changing rules, scarce labeled examples, or a need for explained verdicts.

## Evidence and limitations

This was a research preview at the time; specialized classifiers trained on high-quality large-scale labeled data may be more accurate, and inference latency and compute cost limit full-scale use. Some evaluation differences were not statistically significant.

[Source](https://openai.com/index/introducing-gpt-oss-safeguard)
