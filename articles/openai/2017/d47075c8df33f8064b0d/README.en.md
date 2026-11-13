# Roboschool: Open-Source Robotics Simulation Environments

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-05-15

The article introduces Roboschool, an open-source robotics simulation built on Bullet and integrated with OpenAI Gym, launched with 12 environments—8 serving as free replacements for existing MuJoCo environments with adjusted locomotion behavior. New humanoid tasks include following a moving target, turning, and recovering from falls, and the platform supports training multiple agents together, such as multiplayer Pong. It also shows a failure case where policies in adversarial training oscillate repeatedly.

## Practical use

Offers a reference for environment design in interactive locomotion control, disturbance recovery, and multi-agent training, and highlights that simple forward-progress tasks can mask policy fragility.

## Evidence and limitations

The policies shown are simulated, with no evidence of transfer to real robots; some gaits remain unnatural, multi-agent co-training may fail to converge, and licensing and availability descriptions reflect the situation at the time.

[Source](https://openai.com/index/roboschool)
