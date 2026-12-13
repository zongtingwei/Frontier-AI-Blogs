---
article_id: 527fa4738dcd75e9f00a
source_content_hash: df185977fc9c3e45025b7a46a5c8d501bc6fb57ca49cb1e4e372e03af43e8bb0
source_summary_hash: 0a49447e4302dadf39be9db19aa98086c60cd930b8de9387a2b364b3d316802f
generated_at: '2026-12-13T12:40:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: how capable they are depends heavily on how they are connected to the
  robot
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:17+00:00'
  input_hash: 2de3c1708575a4525812ec145a5468c338c0e38c1c2c659647f27a5fb4e17fc6
---

# Claude plays robotics

Anthropic systematically evaluated multiple language models on robot control, covering classic control, quadruped and humanoid robots (Unitree Go2 and G1), and robotic arm manipulation, tested through four interfaces: direct torque control, writing Python controllers, reinforcement learning training, and supervised pre-trained policies (including the MolmoAct VLA). Performance depended heavily on the abstraction level of the control interface: direct low-level control mostly failed (overall success rates of only 0–5.5% on LIBERO), while models could complete simple navigation and manipulation tasks when paired with pre-trained gait policies or simple directional tools such as a compass. Newer models showed clear improvement in iterating from failures and in using supervised pre-trained policies, but bottlenecks remain in spatial memory, self-localization, and open-loop planning.

## Practical use

Offers concrete evaluation methods and score differences for language model robot capability across control interfaces, useful for designing capability benchmarks, judging how much pre-trained policies and perception tools (such as pointers or a compass) improve performance, and factoring access level into safety assessments.

## Evidence and limitations

Evaluations were mostly in MuJoCo simulation with limited real-robot exploration; the simulator was paused during direct control tests to avoid inference latency (non-real-time), most experimental cells had only about 35 trials with high noise, and real-robot trials were few. The conclusions are official preliminary observations and do not guarantee reliability of deployed systems.

[Source](https://www.anthropic.com/research/claude-plays-robotics)
