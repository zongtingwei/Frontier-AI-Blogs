---
article_id: 2d6c85bd3e8673cf6c78
source_content_hash: e7e1e5e691fa076d6c59e5322a82d43807bfc285c0ba1243c84bc1ea7dd3e5a2
source_summary_hash: f7daebe63822444879ab130500af3ba3ba5fad6e8c616eaed5acbfec78b9cf1d
generated_at: '2026-12-18T01:59:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we randomize a large set of ninety-five properties that determine the
  dynamics of the environment
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:42+00:00'
  input_hash: b69eb1fe474ddfd52aa79ede4b31f2ab1d8f6d4edc3411ed05eed4e74acc2280
---

# Generalizing from Simulation

OpenAI describes two techniques for training robots entirely in simulation and deploying them on real hardware. Dynamics randomization varies 95 environment properties during training (link masses, friction, action delays, observation noise), enabling an LSTM policy to push a puck and adapt to unknown real-world dynamics, while a feedforward network failed on this task. A separate end-to-end RL system maps vision directly to actions, using the HER algorithm to learn from binary rewards with an asymmetric actor-critic setup (critic sees full state, actor sees only RGB and depth) plus visual domain randomization, for a fetch-and-place task.

## Practical use

Explains simulation-to-reality training methods that don't require matching real-world appearance or dynamics, including implementation details of dynamics randomization and HER, and design ideas for closed-loop robot control.

## Evidence and limitations

Both methods raise compute costs: dynamics randomization slows training roughly 3x, and learning from images is about 5–10x slower than from state. This reflects OpenAI research at the time on simple tasks like puck pushing, and the authors' views on a path to general robotics are opinions.

[Source](https://openai.com/index/generalizing-from-simulation)
