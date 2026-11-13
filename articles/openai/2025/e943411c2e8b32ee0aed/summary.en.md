---
article_id: e943411c2e8b32ee0aed
source_content_hash: a402667affb07e9886e06e60ee9ff81e37184bb5e30f6ac2c9fdb7ae11cd639e
source_summary_hash: fb5e4323ce961e2c434cbe8cf9eeeb2a1b88e85c3e256d1b9a5d8a14f46b6a70
generated_at: '2026-11-13T10:49:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: trained to reason from a provided policy in order to label content
  under that policy.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:08+00:00'
  input_hash: f42d320ff21f8a96fa92d57b28a20fa227f419da3d676005b041cd87163745d8
---

# gpt-oss-safeguard technical report

The article introduces gpt-oss-safeguard-120b and 20b, two open-weight reasoning models post-trained from gpt-oss to classify text according to developer-provided policies, covering licensing, reasoning-effort options, and structured output support. The page outlines the report's safety evaluations with the base models as baselines, noting that chat safety and multilingual tests do not directly measure policy-classification performance, and that these models are not recommended as core end-user conversational models.

## Practical use

Helps assess whether policy-driven content classification fits the models' positioning, and to distinguish classification capability from chat-safety metrics when reading the technical report.

## Evidence and limitations

The page is only a report overview without concrete benchmark scores or experimental details. The absence of new bio/cyber training data and the reuse of the original model's risk analysis are official statements, not new experimental evidence presented here.

[Source](https://openai.com/index/gpt-oss-safeguard-technical-report)
