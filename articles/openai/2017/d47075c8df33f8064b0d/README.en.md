# Roboschool

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-05-15

Roboschool is an open-source robotics simulation software integrated with OpenAI Gym, built on the Bullet physics engine, avoiding MuJoCo's paid license restrictions. At release it offered twelve environments: eight free alternatives to MuJoCo environments adjusted to be more realistic, harder Humanoid variants (HumanoidFlagrun, HumanoidFlagrunHarder), and multiplayer Pong. It supports training multiple agents in the same environment, includes an agent_zoo folder with trained policies, and a demo_race script.

## Practical use

Readers can reproduce and extend robotics control experiments from Gym without a paid license, using the officially provided trained policies and racing demo scripts, and reference the analysis of policy oscillation issues in multi-agent adversarial training.

## Evidence and limitations

Content reflects the product state at release (officially reported); some experimental environments, such as multiplayer Pong, worked poorly for simultaneous training, with neither agent's policy learning anything useful after hours of training.

[Source](https://openai.com/index/roboschool)
