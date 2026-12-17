---
article_id: 467a71bde20b94afd467
source_content_hash: 88d45d2dd5b39bd3bfe66033fac0f0ca1ab7cfda15c3ec61bc0bbf8973d5fbf2
source_summary_hash: 643ed90cc20e69249564187f3d5920cbe2603e1301e6535adddd8d4a3818b600
generated_at: '2026-12-16T12:54:00+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Our LLM filters evaluate code quality from four dimensions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:00+00:00'
  input_hash: b73ea6c81201191dfb0a1a9c2d98959cab6209a90e5a23eb431cdf279b714c4f
---

# Seed-Coder Open-Sourced: Building Code Training Data with LLM Filtering

ByteDance Seed introduced a model-centric code data pipeline that uses LLMs to filter data for readability, modularity, clarity, and reusability, and employed a 1.3B scorer to scale GitHub code processing. It produced a 6-trillion-token pretraining corpus and 1.2 trillion tokens of web code data. The resulting 8B Seed-Coder family includes Base, Instruct, and Reasoning versions; the team reported a 19.2% resolved rate on SWE-bench Verified, 146.5 on IOI'2024, and a Codeforces ELO of 1,553.

## Practical use

It documents concrete procedures for code pretraining-data filtering, instruction-data construction, and LongCoT reinforcement learning, offering a reference for low-human-effort data pipelines and small code-model training.

## Evidence and limitations

The performance and ablation results are self-reported, and the blog presents only part of the evaluation. Because the models were pretrained solely on 6 trillion code tokens, the team explicitly notes limited general natural-language understanding and broader-task capability; the results do not establish general-purpose model quality.

[Source](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated)
