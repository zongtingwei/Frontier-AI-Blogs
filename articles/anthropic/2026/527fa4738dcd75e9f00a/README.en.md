# Claude plays robotics

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-09

Anthropic systematically evaluated multiple language models on robot control, covering classic control, quadruped and humanoid robots (Unitree Go2 and G1), and robotic arm manipulation, tested through four interfaces: direct torque control, writing Python controllers, reinforcement learning training, and supervised pre-trained policies (including the MolmoAct VLA). Performance depended heavily on the abstraction level of the control interface: direct low-level control mostly failed (overall success rates of only 0–5.5% on LIBERO), while models could complete simple navigation and manipulation tasks when paired with pre-trained gait policies or simple directional tools such as a compass. Newer models showed clear improvement in iterating from failures and in using supervised pre-trained policies, but bottlenecks remain in spatial memory, self-localization, and open-loop planning.

## Practical use

Offers concrete evaluation methods and score differences for language model robot capability across control interfaces, useful for designing capability benchmarks, judging how much pre-trained policies and perception tools (such as pointers or a compass) improve performance, and factoring access level into safety assessments.

## Evidence and limitations

Evaluations were mostly in MuJoCo simulation with limited real-robot exploration; the simulator was paused during direct control tests to avoid inference latency (non-real-time), most experimental cells had only about 35 trials with high noise, and real-robot trials were few. The conclusions are official preliminary observations and do not guarantee reliability of deployed systems.

[Source](https://www.anthropic.com/research/claude-plays-robotics)
