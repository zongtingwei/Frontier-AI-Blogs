# How AI training scales

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-12-14

OpenAI's gradient noise scale is a statistical metric that predicts the maximum useful batch size in neural network training. Experiments on image recognition, language modeling, Atari games, and Dota validated the prediction, showing the noise scale typically grows by an order of magnitude during training, and harder tasks and stronger models tolerate larger batch sizes.

## Practical use

Helps practitioners estimate the effective batch size ceiling for data parallelism before training begins, avoiding wasted compute from excessive parallelism and informing trade-offs between training time and total compute cost; it can also inform speculation about the parallelizability of future larger models.

## Evidence and limitations

Conclusions rest on the tasks tested at the time of writing, with some evidence (e.g., stronger models showing higher noise scale on the same datasets) marked as preliminary. Predictions are approximations, not exact, and extrapolations to the future are the authors' speculation, not guarantees about specific systems.

[Source](https://openai.com/index/how-ai-training-scales)
