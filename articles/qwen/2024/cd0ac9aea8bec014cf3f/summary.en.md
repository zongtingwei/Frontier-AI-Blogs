---
article_id: cd0ac9aea8bec014cf3f
source_content_hash: 1bb7584a57b71d099ac9df0d959b6d176a444613f758642b6fcad7e5660b3392
source_summary_hash: 628135715dfacc84c71efa0a7d06be6b4f7509f6ca623350794e1400e90fc8ac
generated_at: '2026-11-16T12:47:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We have extended the model's context length from 128k to **1M**
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:17+00:00'
  input_hash: d0766fab6880ea1523db837726ff19b3e9fdf732621877b14e6732043808cb01
---

# Qwen2.5-Turbo: Extending Context Length to 1M Tokens

The blog introduces Qwen2.5-Turbo, extending context length from 128K to 1M tokens (about one million English words or 1.5 million Chinese characters), achieving 100% accuracy on the 1M Passkey Retrieval task and scoring 93.1 on RULER, surpassing GPT-4's 91.6. With sparse attention, time to first token for 1M-token inputs dropped from 4.9 minutes to 68 seconds, a 4.3x speedup; pricing stayed at ¥0.3 per 1M tokens. It was available at the time via Alibaba Cloud API and HuggingFace/ModelScope demos.

## Practical use

Useful for learning the long-context performance metrics and inference optimization data of this version, and the OpenAI-compatible API calling method; demo examples illustrate applications like long-novel summarization and repository-level code assistance.

## Evidence and limitations

Performance figures are self-reported; the official team acknowledges the model remained unstable on real-world long-sequence tasks and that inference costs limited larger model use; pricing and availability reflect information at release time, not current status.

[Source](https://qwenlm.github.io/blog/qwen2.5-turbo)
