---
article_id: 2d6c85bd3e8673cf6c78
source_content_hash: ab2b0fdf28b39feefc15869ab940284e529437d39ef6ce60fb6a7a3a935d94bf
source_summary_hash: 3f08b4b12754e472be079bf2927f1b4f3cfc62825d9688a76bf17f88ac4f9d2b
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The simulator need not match the real-world in appearance or dynamics
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 59050f55d1cb7042826c72485da53b3d8ccd9be55f4b3c04c5e84ee8397c9c48
---

# Generalizing from simulation

The article describes deploying robot controllers trained entirely in simulation onto physical robots, which use closed-loop feedback to handle environmental variation in simple tasks. Domain randomization covers 95 dynamics properties such as mass, friction, latency, and noise, combined with an LSTM for puck pushing; another approach combines HER, visual domain randomization, and asymmetric actor-critic for image-based control. OpenAI also reported that domain randomization makes training roughly three times slower, and image-based training roughly five to ten times slower than state-based input.

## Practical use

Readers can reference its combination of methods for the sim-to-real gap, sparse rewards, and partial observability, and factor the extra training costs into experiment planning.

## Evidence and limitations

The evidence is limited to the simple robot tasks in the article; general-purpose robotics remains an open research direction, and a few real-world self-calibration routes do not amount to demonstrated general capability.

[Source](https://openai.com/index/generalizing-from-simulation)
