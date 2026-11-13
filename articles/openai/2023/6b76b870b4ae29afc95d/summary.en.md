---
article_id: 6b76b870b4ae29afc95d
source_content_hash: 37aae43fdebdf204375f98fc9e5acf391e103bed05b8ba7b646b603bf43d5d2f
source_summary_hash: 2cde3f53a0fc4b035d14fada0018c7bf19071ad104332fc61df225139dcd8d2f
generated_at: '2026-11-13T10:56:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This is a new way to more reliably connect GPT's capabilities with
  external tools and APIs.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: b5c25d20db4056808142fe756c6cbb2d35db5fe0a0a3534e7f0c6d9cbb283ae2
---

# Function calling and other API updates

The article describes function calling in the Chat Completions API at the time: developers describe functions, and the model can output JSON containing call arguments, used to connect external tools, convert natural-language requests, or extract structured information. Updates also included new versions of GPT-4 and GPT-3.5 Turbo, 16K context, and price cuts on embeddings models and input tokens. A follow-up note extended support for some older versions and stressed the importance of pinned versions and task evaluations for migration.

## Practical use

Helps clarify the basic division of labor in tool calling: the model generates arguments while the application executes them, with version comparisons used to evaluate real task performance.

## Evidence and limitations

Model versions, prices, and support timelines are historical information. Model upgrades can cause regressions on some tasks, and untrusted content in tool outputs can induce unintended actions.

[Source](https://openai.com/index/function-calling-and-other-api-updates)
