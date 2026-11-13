---
article_id: d6b9f5e651b1891e950e
source_content_hash: 6413e6a01c871567e9d63b63fb2abbaf3e1f6123295bb76cbb0e9a1e9781b29e
source_summary_hash: 1465ee9a389bfe77cc7c43be6283316d06e1b72a161699466bb36fab21ac713a
generated_at: '2026-11-13T10:42:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On several of these evaluations, it approaches GPT-6 Astra’s performance
  at substantially lower cost.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: ce200bd72c29ed22e93f291b76041524952e12c5e7283d58b25d34ed1095a0d6
---

# GPT-6.1 Sol

The article introduces GPT-6.1 Sol, positioned as a model balancing capability and cost: at the time it cost $2 per million input tokens, $0.10 per million cached input tokens, and $10 per million output tokens, with standard input and output prices at one-fifth of Astra's. Official evaluations reported that it outperformed GPT-6 Sol on coding, document understanding, business automation, computer use, and scientific workflows, approached Astra on some tasks, and improved factual accuracy and constraint adherence.

## Practical use

It serves as a historical selection reference comparing task capability, reasoning strength, caching cost, and per-task cost, particularly for agent workflows that repeatedly reuse context.

## Evidence and limitations

Conclusions are limited to the listed benchmarks and test settings; research conditions may differ from real products, competitor figures come from public reports, and factuality and safety tests deliberately used hard cases, so they do not represent everyday error rates or real scientific outcomes.

[Source](https://openai.com/index/introducing-gpt-6-1-sol)
