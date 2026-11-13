# OpenAI Five Benchmark: Results

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-08-06

The article reports that OpenAI Five won the first two games against a team of 99.95th-percentile Dota players at the Benchmark, but lost the third after the audience adversarially picked unfavorable lineups for it. The system used win-probability predictions and tree search to select lineups and showed predictions of variables such as future positions; the article also describes tooling for retraining network parameters across six major revisions, allowing continued development without full retraining from scratch each time.

## Practical use

An engineering case for competitive evaluation of multi-agent systems, visualizing internal predictions, and inheriting parameters after network architecture changes; it also shows how lineup conditions affected match outcomes.

## Evidence and limitations

Results come from specific opponents and a limited number of games. The model's output win probabilities were not demonstrated in the article to be calibrated to true win rates, and transfer of its capabilities to real-world complex tasks was not validated.

[Source](https://openai.com/index/openai-five-benchmark-results)
