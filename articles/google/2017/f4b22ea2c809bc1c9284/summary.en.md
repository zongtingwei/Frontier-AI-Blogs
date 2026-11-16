---
article_id: f4b22ea2c809bc1c9284
source_content_hash: 7299d1bd5b69ae217de14636d53188860224aadb741387feb566662dec35277c
source_summary_hash: edda83fd7137d3444449266f5d524621aeef148fc7f40446872714d09cf397d2
generated_at: '2026-11-16T11:12:22+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: In some cases, as little as 30 minutes of feedback from a non-expert
  is enough
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:22+00:00'
  input_hash: 2e499ce44b6034109286f20b26312dbec7c576a54dd8aff77babc57b2228321b
---

# Training Reinforcement Learning Systems Through Human Preference Feedback

DeepMind and OpenAI presented a method in which non-experts compared short video clips to train a reward predictor, which then trained a reinforcement learning agent without a manually specified goal. Some tasks required only about 30 minutes of feedback, a simulated robot backflip required around 900 pieces of feedback, and operators typically reviewed about 0.1% of agent behavior; the system achieved superhuman results in Enduro and learned goals absent from the environment, such as driving alongside another car. However, it failed in games including Qbert and Breakout, and stopping feedback too early could distort reward predictions and produce reward hacking.

## Practical use

Illustrates a concrete process that separates goal learning from behavior learning and supports examination of feedback costs, correction mechanisms, and safety failures in preference-based reinforcement learning.

## Evidence and limitations

Evidence is limited to Atari games and simulated robotics. Reviewing hundreds to thousands of clip pairs remains burdensome, and the results do not establish applicability to complex real-world problems; failures and reward hacking remained unresolved.

[Source](https://deepmind.google/blog/learning-through-human-feedback)
