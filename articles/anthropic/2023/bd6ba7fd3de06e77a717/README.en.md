# Tracing model outputs to the training data

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-08-08

The post covers Anthropic's paper 'Studying Large Language Model Generalization with Influence Functions,' which extends influence functions to language models up to 52 billion parameters to identify the training sequences most influential on a given output. Generalization patterns grow more abstract with scale: an 810M-parameter model's influential sequences mostly share surface token similarity, while the 52B model shows topic-level links (e.g., AI survival instinct, cross-lingual influence). Influence follows a power-law distribution but is fairly diffuse, suggesting outputs are not token-by-token recitation of training examples; influence is roughly uniform across layers, though specific queries tend to localize to lower layers (wording) and middle layers (abstract topics).

## Practical use

Useful for understanding which training data drives model outputs, judging whether generalization is memorization or abstract representation, and as a methodological reference for combining top-down influence analysis with mechanistic interpretability (locating neurons and circuits).

## Evidence and limitations

The paper targets pretrained models; extension to fine-tuning settings like supervised learning and RLHF remains unexplored, and influence functions are counterfactual approximations rather than exact measures. Conclusions rest on specific 810M–52B models and a small number of query examples, with cross-lingual experiments covering only Korean and Turkish translation cases.

[Source](https://www.anthropic.com/research/influence-functions)
