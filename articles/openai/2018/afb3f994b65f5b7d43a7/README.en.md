# Learning Dexterity

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-07-30

The article describes Dactyl, which trains in simulation with randomized physics and visual conditions and then controls a real robot hand to manipulate objects without real-world fine-tuning. The system combines fingertip positions and three RGB cameras with separate vision and control networks. In the cube experiments, randomization with vision estimation achieved a median of 11.5 consecutive successes (13 under motion-tracking conditions), versus 0 for the non-randomized motion-tracking version, supporting sim-to-real transfer for this task.

## Practical use

Offers concrete references for robotics research on domain randomization, decoupled perception and control, memory networks, and hardware timing debugging, and demonstrates validating transfer through physical experiments.

## Evidence and limitations

Validation is limited to a specific robot hand and object reorientation task, with weaker performance on the sphere. The new prism used a retrained policy, so the results cannot be read as a single policy generalizing directly to arbitrary objects.

[Source](https://openai.com/index/learning-dexterity)
