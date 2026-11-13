# OpenAI Five defeats Dota 2 world champions

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-04-15

The article reports that OpenAI Five defeated world champions OG in two live games in a row, and demonstrated the ability to team up with humans without training specifically for cooperation. OpenAI attributed the main progress to training scale: the system trained for ten months with roughly 45,000 years' worth of simulated self-play, an eightfold increase in training compute over the earlier stage. The team also described tooling for continued training across model and game-rule changes, and announced plans at the time to run public experiments via Arena to test whether the system could be reliably beaten.

## Practical use

Provides a case study for large-scale reinforcement learning engineering covering long-duration training, parameter transfer across changes, and public adversarial testing, and shows self-play strategies can transfer to human-AI teaming.

## Evidence and limitations

The final version used only 17 heroes, and an expanded hero pool had not reached professional level. Evidence on human-AI cooperation came mainly from demonstrations and tester feedback, and the huge training experience required limits real-world applicability.

[Source](https://openai.com/index/openai-five-defeats-dota-2-world-champions)
