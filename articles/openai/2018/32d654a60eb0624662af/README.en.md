# Learning concepts with energy functions

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-11-07

OpenAI's blog describes an energy-based model that represents concepts as energy functions E(x,a,w), where x is a world state, a an attention mask, and w a concept conditioning vector, built on a relational network architecture. The same network can both recognize concepts (by modifying the attention mask) and generate them (by moving entity positions). The model learns concepts like near, above, between, and closest expressed over 2D point sets from just 5 demonstrations, and transfers concepts learned in a 2D particle environment to a 3D physical robot environment without retraining.

## Practical use

Shows the concrete method of modeling concepts with energy functions—zero energy when the concept holds, high energy otherwise—and a single network supporting both generation and recognition, which can inform few-shot concept learning and cross-domain transfer designs.

## Evidence and limitations

Results come from 2D particle experiments and the 3D robot environment described in the blog; concepts are limited to simple visual, spatial, proximity, and temporal relations. Integration with decision-making policies and richer 3D environments had not yet been explored, and the blog lists these as future work.

[Source](https://openai.com/index/learning-concepts-with-energy-functions)
