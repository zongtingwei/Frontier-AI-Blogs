---
article_id: 7d4417b6f1fa840b3406
source_content_hash: fe6f44fc0f37339da0998bd2d6a6fa7375f7522d4d2f0d8daf20970cace7d801
source_summary_hash: ada971b21e5da7655d3ca5aa4051a48f171083cd5f3018e1d586219558c01709
generated_at: '2026-12-18T02:48:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A2C is a synchronous, deterministic variant of Asynchronous Advantage
  Actor Critic (A3C) which we’ve found gives equal performance
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:55+00:00'
  input_hash: 50ddc87b10ffa82b536f33064e67ed890f9f06090c101bf56d8e233635b89ea1
---

# OpenAI Baselines: ACKTR & A2C

OpenAI Baselines added two reinforcement learning algorithm implementations: ACKTR (Actor-Critic using Kronecker-factored Trust Region) and A2C, a synchronous, deterministic variant of A3C. ACKTR updates along natural gradient directions, making it more sample-efficient than first-order methods like A2C, and its KFAC update costs only about 10-25% more computation per update than a standard gradient update. OpenAI reported that synchronous A2C outperforms its asynchronous counterpart and is more cost-effective than A3C on a single-GPU machine.

## Practical use

The post explains the principles behind and trade-offs between the two algorithms, and includes benchmarks across 49 Atari games comparing ACKTR against A2C, PPO, and ACER, which can inform algorithm selection.

## Evidence and limitations

Performance comparisons rest on Atari benchmarks at the time of publication and official reports; ACKTR hyperparameters were tuned only on Breakout, and results reflect the blog's release date rather than current versions.

[Source](https://openai.com/index/openai-baselines-acktr-a2c)
