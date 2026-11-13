---
article_id: 766b5a24063f965e4f7e
source_content_hash: a38ab568de5a17c2b9fda3a7de5fded4bb6e063b663c43f99be8ff7dcb27a653
source_summary_hash: 27770ed82cfc99ed95beaa4cd9da4b12d25cc980631a3ff3f8b64e59f7f68456
generated_at: '2026-11-13T10:50:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our work builds on the synergistic relationship between local model-based
  control, global value function learning, and exploration.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 5dd5cd442c63c3d0cac02919d29abd23196abe1129d22b21704c07e79eba9948
---

# Plan online, learn offline: Efficient learning and exploration via model-based control

The summary proposes the POLO framework, combining local trajectory optimization, global value function learning, and exploration for agents with an internal model that must act and learn continuously. Trajectory optimization helps cope with value approximation error and stabilizes learning, while the value function shortens planning horizons; with uncertainty estimation enabling temporally coordinated exploration, the system solved simulated tasks including humanoid locomotion and in-hand dexterous manipulation using an amount of interaction experience equivalent to a few minutes of real-world time.

## Practical use

A research reference for combining model predictive control with value learning, focused on exploiting their complementarity to improve planning, sample efficiency, and exploration.

## Evidence and limitations

Only a summary was provided, with no specific benchmark numbers or implementation details. The few-minutes figure refers to equivalent interaction experience, not actual training time, and task results come from simulated environments.

[Source](https://openai.com/index/plan-online-learn-offline)
