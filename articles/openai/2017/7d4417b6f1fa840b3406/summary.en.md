---
article_id: 7d4417b6f1fa840b3406
source_content_hash: 0f07d28e462d2c707ac7a41b9d01fde343d1d4437dbaf163d9ea1b2458883f9e
source_summary_hash: 029da1da066dd5f3ed4ace5de48d134dbb38480165bd2aa27769cd14763c529a
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: ACKTR is a more sample-efficient reinforcement learning algorithm than
  TRPO and A2C
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:07+00:00'
  input_hash: 7b780a7c9e9a3f5f9ec54870001d7a35e4fe69f5ff9754fe78aca663626fcd01
---

# OpenAI Baselines: ACKTR & A2C

The article introduces the then-released ACKTR and A2C implementations: ACKTR combines actor-critic, trust-region optimization, and Kronecker-factored approximations of natural gradients to improve sample efficiency, with OpenAI reporting roughly 10% to 25% more computation per update than standard gradient updates. A2C synchronously aggregates experience from multiple actors, enabling efficient large-batch GPU computation. The article includes comparisons on Atari and other tasks and reports that its synchronous A2C outperformed its own asynchronous implementation.

## Practical use

It helps distinguish environment-interaction costs from per-update compute costs when weighing natural gradient methods against synchronous actor-critic implementations.

## Evidence and limitations

The conclusions depend on the article's implementations, hardware, and benchmarks; ACKTR hyperparameters across the 49 Atari games were tuned only on Breakout, so superiority on all tasks cannot be assumed.

[Source](https://openai.com/index/openai-baselines-acktr-a2c)
