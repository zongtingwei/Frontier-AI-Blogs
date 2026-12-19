---
article_id: c23fd24e1cf8ad7361de
source_content_hash: 893e7792a0d0432939f57afd624882dcc5b49250b91ea54bdde1bd9f801d5fca
source_summary_hash: d985ade3138952d0b26f4deb5fff32f922cef1cabbe3c764c00f0b65e4c70141
generated_at: '2026-12-19T06:35:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a suite of environments and tools for measuring progress towards reinforcement
  learning agents
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:22+00:00'
  input_hash: d12c6ab3fea5b5aea4abf61e5152cc059caebcd9efb03c529c7455fa92692523
---

# Safety Gym

OpenAI released Safety Gym, a suite of environments and tools for measuring progress on reinforcement learning agents' adherence to safety constraints during training. It includes three robots (Point, Car, Doggo), three tasks (Goal, Button, Push) at two difficulty levels each, where agents navigate cluttered environments and unsafe behaviors like collisions incur a cost separate from the task reward. OpenAI also released the Safety Starter Agents codebase and benchmarked PPO, TRPO, their Lagrangian-penalized variants, and CPO.

## Practical use

Useful for researching and comparing constrained RL algorithms on safe exploration; the official benchmark results and learning curves (using metrics like average episode return and total cost) provide a starting point for building experiments, and the accompanying code supports reproduction and follow-up research.

## Evidence and limitations

The benchmark results are preliminary, covering only the listed algorithms and simulation environments in the suite, and do not reflect real-world safety; the finding that Lagrangian methods outperform CPO overturns a prior result in the field and needs further validation; the hardest environments may be too difficult for existing techniques at the time.

[Source](https://openai.com/index/safety-gym)
