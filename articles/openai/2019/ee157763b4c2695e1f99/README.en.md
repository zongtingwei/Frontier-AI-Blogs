# OpenAI Five defeats Dota 2 world champions

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-04-15

OpenAI reports that OpenAI Five beat world champion Dota 2 team OG in two straight games at the OpenAI Five Finals, calling it the first AI to defeat professional esports players in a live event. This version used 8x the training compute of the 2018 The International version, totaling 800 petaflop/s-days and about 45,000 years of Dota self-play, and won 99.9% of games against the TI version. Trained continuously since June 2018, the model transferred across scale and rule changes; cooperative mode showed zero-shot transfer with human teammates, and OpenAI announced a public OpenAI Five Arena test (April 18–21, 2019) before retiring the competitive version.

## Practical use

A historical case study of large-scale deep RL (PPO on the Rapid system) in a complex game, covering compute investment, transfer learning practices, and public testing arrangements.

## Evidence and limitations

The blog is OpenAI's self-reported account, and questions such as whether Arena could be exploited were unverified at the time. Training with a widened pool of 25 heroes failed to reach professional level for undiagnosed reasons, and the authors acknowledge that reducing the massive simulated experience required remains an unsolved RL problem.

[Source](https://openai.com/index/openai-five-defeats-dota-2-world-champions)
