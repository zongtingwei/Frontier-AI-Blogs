---
article_id: 96322b294d065cf6a4d9
source_content_hash: 109c594e1e7e49b0e6c0b72171d94de4612e551058544c95de3223c9317bcc70
source_summary_hash: 8f997aad4bcee1e484327571bebb5ee3f2f7a122910ccae39d5dfb62ce22270c
generated_at: '2026-12-18T01:59:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: adding adaptive noise to the parameters of reinforcement learning algorithms
  frequently boosts performance
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:40+00:00'
  input_hash: 88ff683feb8df07b6cf95d2cf724adeab3f5442c97115ee361d472addc1b2cb7
---

# Better Exploration with Parameter Noise

The blog describes adding adaptive noise to the parameters of a neural network RL policy instead of the traditional action-space noise, keeping exploration consistent across time steps. On HalfCheetah, after 20 episodes of training the policy scored about 3,000 versus roughly 1,500 with action noise. Implementation uses layer normalization to handle differing layer sensitivities and self-adapts noise scale by measuring perturbation effects on the action space; OpenAI released baseline code integrating the technique for DQN, DDPG, and others with Atari and MuJoCo benchmarks.

## Practical use

Helps readers understand how parameter-space noise differs from action-space noise and when to use each; those implementing RL exploration can reference the adaptive noise-scaling scheme and open-source baseline code.

## Evidence and limitations

Results are OpenAI-reported research experiments on Gym, a subset of Atari, and MuJoCo simulation tasks; the blog describes the method as of that time and does not address real-world application.

[Source](https://openai.com/index/better-exploration-with-parameter-noise)
