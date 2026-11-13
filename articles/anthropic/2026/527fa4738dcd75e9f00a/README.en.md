# Claude plays robotics

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-09

The research compares multiple models on classic control, robot locomotion, and robotic arm manipulation, covering direct action, writing controllers, training reinforcement learning policies, and supervising pretrained policies. Newer models improve overall, but capability depends heavily on robot embodiment and interface: low-level manipulation full success rates were only 0–5.5%, improving markedly with pretrained policies or directional tools. On standard arm tasks, language-model supervision still underperformed policies running alone, though some new tasks showed gains.

## Practical use

Provides a reference for robotics evaluation and system design: control interfaces, perception aids, pretrained policies, and latency conditions should be included in assessments, rather than inferring whole-system capability from bare model performance.

## Evidence and limitations

Most results come from simulation, with some control experiments pausing the simulator to exclude inference latency and thus not equivalent to real-time control; real Go2 trials were limited, and spatial memory, long-horizon planning, and stable execution remain clear weaknesses.

[Source](https://www.anthropic.com/research/claude-plays-robotics)
