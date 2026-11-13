---
article_id: 49bd957aa3cd1509fccc
source_content_hash: a57023e9228e1a2562e7a47c632078b0db19c1a5e5119102d49b2ebb8531bdd0
source_summary_hash: fcced52862069e26f74d88d4221cbc721f7ca8a5badfa5e14d089536a8ae4689
generated_at: '2026-11-13T10:51:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: EPG trains agents to have a prior notion of what constitutes making
  progress on a novel task.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: ceafdb10a2b3f8cfbb6c5746c228ed719c0f8c145376cb278d744bd4834c50d7
---

# Evolved Policy Gradients

The article introduces Evolved Policy Gradients (EPG), an experimental meta-learning method that encodes task experience into a learnable loss function rather than directly into a policy or policy initialization. The inner loop trains a policy from scratch, while the outer loop optimizes the loss network via evolution strategies based on the resulting returns. In official experiments, a loss learned on right-side goals helped the agent learn to reach new left-side goals and adapt faster than PPO in tests.

## Practical use

Serves as a reference for optimizing the learning algorithm itself, exploration priors, and out-of-distribution task adaptation, especially for comparing loss-learning versus policy-learning meta-learning approaches.

## Evidence and limitations

Generalization evidence comes from a small set of related tasks, and the learned loss is unlikely to apply directly to very different tasks. The authors explicitly state EPG trades generality for performance, so it cannot be claimed to universally outperform standard RL.

[Source](https://openai.com/index/evolved-policy-gradients)
