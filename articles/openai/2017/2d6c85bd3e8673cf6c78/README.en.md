# Generalizing from Simulation

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-19

OpenAI describes two techniques for training robots entirely in simulation and deploying them on real hardware. Dynamics randomization varies 95 environment properties during training (link masses, friction, action delays, observation noise), enabling an LSTM policy to push a puck and adapt to unknown real-world dynamics, while a feedforward network failed on this task. A separate end-to-end RL system maps vision directly to actions, using the HER algorithm to learn from binary rewards with an asymmetric actor-critic setup (critic sees full state, actor sees only RGB and depth) plus visual domain randomization, for a fetch-and-place task.

## Practical use

Explains simulation-to-reality training methods that don't require matching real-world appearance or dynamics, including implementation details of dynamics randomization and HER, and design ideas for closed-loop robot control.

## Evidence and limitations

Both methods raise compute costs: dynamics randomization slows training roughly 3x, and learning from images is about 5–10x slower than from state. This reflects OpenAI research at the time on simple tasks like puck pushing, and the authors' views on a path to general robotics are opinions.

[Source](https://openai.com/index/generalizing-from-simulation)
