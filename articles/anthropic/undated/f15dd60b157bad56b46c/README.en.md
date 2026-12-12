# Circuits Updates – December 2026

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Anthropic's interpretability team describes improvements to natural language autoencoders (NLAs): new methods read activations from multiple layers and pool context with a learned attention layer, making explanations more sensitive to text details; the team reports reduced confabulation in internal use. They also built higher-quality audit-task-based evals testing whether NLAs can reveal latent knowledge, detect when a model has been misled by its prompt, and find fabricated content. On Qwen3-8B, the improved NLA beats the original recipe on most evals, and they find RL returns diminish sharply after about 100 steps.

## Practical use

Offers NLA researchers two concrete improvements adopted internally (multi-layer activation reading, attention-based context pooling) plus a reusable audit-style eval approach, with links to papers, a long LessWrong writeup, and code for reproduction.

## Evidence and limitations

The authors state these are preliminary lab-share results, not a mature paper; improvements were only evaluated on Qwen3-8B, the RL-diminishing-returns conclusion comes from their own evals, and the reduced-confabulation claim is internal team experience without quantitative data.

[Source](https://transformer-circuits.pub/2026/december-update/index.html)
