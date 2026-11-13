# OpenAI Five Technical Report: Playing Dota 2 with Large-Scale Deep Reinforcement Learning

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/2430e6be6e958cdfc8e4c393235d60c1cbbd4df10d7885d201a29b42709fed2e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-12-13

OpenAI Five is a self-play RL agent trained with PPO, using an approximately 159M-parameter, single-layer LSTM with 4,096 units and a copy of the same policy for each of five heroes; its Rapid training platform uses up to 1,536 optimizer GPUs and effective batches of approximately 2.94M timesteps, consuming an estimated 770±50 PFlops/s·days of optimization compute between June 30, 2018, and April 22, 2019. On April 13, 2019, it defeated Dota 2 world champions OG 2–0 and subsequently achieved a 99.4% win rate across 7,257 OpenAI Five Arena games, with approximately 3,140 wins resulting from opponents abandoning games; the report also introduces the surgery tool for continuing training through environment and model changes, used more than 20 times over ten months, while a control experiment, Rerun, reached and surpassed the original agent in just two months and approximately 150 PFlops/s·days, winning over 98% of games against it. Ablations show sublinear speedups from larger batches, substantial training slowdowns when data staleness exceeds approximately eight versions or samples are reused two to three times, and improved win rates from extending the discount horizon to as long as 6–12 minutes.

## Practical use

The report details large-scale RL engineering, including distributed rollout and optimizer architectures, surgery for continuing training across versions, quantified effects of staleness and sample reuse, and empirical batch-size scaling results. These findings provide a reference for designing long-running distributed reinforcement-learning experiments.

## Evidence and limitations

Results are limited to Dota 2 under the restrictions then in place: only 17 of 117 heroes were supported, illusion-generating items were excluded, and some actions, including item purchases, buybacks, and courier operations, were scripted; Arena counted abandoned games as wins, potentially inflating the win rate, and compute estimates have 5–10% uncertainty. Batch-size ablations cover only early training below TrueSkill 175 and establish no conclusion about linear speedups later in training, while victories over humans are historical tournament results rather than evidence of present-day system capabilities.

[Source](https://cdn.openai.com/dota-2.pdf)
