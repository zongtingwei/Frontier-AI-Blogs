---
article_id: 4a841ea7ec7ce18860ac
source_content_hash: 3950b810811d0970ea90e5584363cf27801786300a60303b4a5b768ebdbeabcd
source_summary_hash: ca3a37ad2379e5499f162d7dd4f8a402f2aa9ade1ef3a0b174f3b7a1fe2d4c43
generated_at: '2026-11-13T10:48:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: At launch, Codex-Spark has a 128k context window and is text-only.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:52+00:00'
  input_hash: c52e6526e8461bac50a3bf53f52ff7d34f5e8104f9afbc082286e702e54e9891
---

# Introducing GPT-5.3-Codex-Spark

The article introduces GPT-5.3-Codex-Spark, a smaller model for real-time coding launched at the time as a research preview for ChatGPT Pro users, with low-latency inference on Cerebras hardware. The company reported generation above 1,000 tokens per second; at launch it supported a 128k context window and text-only input, defaulting to small-scope edits and not running tests on its own. The article also describes connection and reasoning-path optimizations and claims the model completes software engineering benchmarks faster, positioning it for rapid interactive iteration.

## Practical use

Useful for understanding how real-time coding assistants trade off model size, inference hardware, and end-to-end latency, and for planning edit workflows that need fast feedback.

## Evidence and limitations

Speed and benchmark claims are vendor-reported, with task timing based on itemized estimates. The article gives no specific benchmark scores, and the research preview is subject to independent rate limits, capacity, and text-only input.

[Source](https://openai.com/index/introducing-gpt-5-3-codex-spark)
