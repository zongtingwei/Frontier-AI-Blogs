# Learning concepts with energy functions

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-11-07

The article introduces a method using a unified energy function to recognize and generate concepts, taking world states, attention masks, and concept vectors as input and learning relations such as spatial arrangement and quantity of 2D entities from typically five demonstrations. Experiments showed that jointly training recognition and generation improved performance on both tasks, with signs of transfer from recognition-only learning to generation; concepts learned in a 2D particle environment were also applied to tasks in a 3D physics-based robot environment without retraining in the new environment.

## Practical use

A reference for few-shot concept learning and cross-environment transfer, especially for studying how a single state-preference representation can connect recognition, generation, and different action spaces.

## Evidence and limitations

Evidence mainly comes from structured 2D tasks and a 3D physics-based robot environment, with no validation on real physical robots reported. Richer concepts, integration with active decision-making, and language understanding remain future directions.

[Source](https://openai.com/index/learning-concepts-with-energy-functions)
