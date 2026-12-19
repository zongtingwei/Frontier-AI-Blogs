---
article_id: 4a841ea7ec7ce18860ac
source_content_hash: 53e4cb6b26c2f0be08d097a3d092928fead3aaf7cce3ba5dfb85538b4f2d907a
source_summary_hash: 6d53dc6b6b605784942fae93559052ccbe6a563fff17682b43ae40a61d4e1d27
generated_at: '2026-12-19T06:35:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: delivering more than 1000 tokens per second while remaining highly
  capable for real-world coding tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:36:58+00:00'
  input_hash: bcafd55e96724e160489af31f5bf41bd6afd97e9a95113cba1a1b681c5f67a8e
---

# Introducing GPT-5.3-Codex-Spark

OpenAI released the GPT-5.3-Codex-Spark research preview, the first model designed for real-time coding, built in collaboration with Cerebras and running on the Cerebras Wafer Scale Engine 3 with output speeds above 1000 tokens per second. It targets instant interaction in Codex for targeted edits and logic tweaks with a lightweight working style that does not automatically run tests. At launch it is text-only with a 128k context window, available to ChatGPT Pro users with API access limited to a small set of design partners; OpenAI also reported reduced end-to-end latency across all models (80% lower per-turn overhead, 30% lower per-token overhead, 50% lower time to first token).

## Practical use

Developers can try real-time coding collaboration in the Codex app, CLI, and VS Code extension, and learn about the low-latency serving architecture and optimizations described in the post; benchmark numbers can inform model selection.

## Evidence and limitations

It is a research preview limited to ChatGPT Pro users, with API access only for a few design partners; usage is subject to separate rate limits and peak times may involve queuing or restricted access. SWE-Bench Pro and Terminal-Bench 2.0 scores are officially self-reported evaluations with estimated timings; the model outputs text only with a 128k context, and safety assessments concluded it does not reach the Preparedness Framework high-capability thresholds.

[Source](https://openai.com/index/introducing-gpt-5-3-codex-spark)
