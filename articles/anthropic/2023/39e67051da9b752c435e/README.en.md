# Measuring faithfulness in Chain-of-Thought reasoning

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-07-18

The research tests whether a model's stated reasoning faithfully reflects its actual answering process by inserting mistakes or paraphrases into chain-of-thought and observing how answers change. Results show that models' reliance on the chain of thought varies substantially across tasks, and performance gains cannot be explained solely by extra inference computation or information in specific phrasings. Across most tested tasks, larger, stronger models showed lower reasoning faithfulness, suggesting model scale and task choice matter.

## Practical use

Offers an intervention-based approach for evaluating reasoning explanations, and reminds researchers to measure whether models actually rely on stated reasoning separately from answer accuracy.

## Evidence and limitations

Conclusions are limited to the models, tasks, and intervention methods studied; the summary gives no specific scales, datasets, or numbers, so the findings should not be generalized as universal rules for all large models.

[Source](https://www.anthropic.com/research/measuring-faithfulness-in-chain-of-thought-reasoning)
