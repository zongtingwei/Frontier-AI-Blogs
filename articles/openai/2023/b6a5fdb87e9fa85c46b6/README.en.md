# Improving Mathematical Reasoning with Process Supervision

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-05-31

OpenAI describes reward models trained with process supervision—rewarding each correct step in a reasoning chain rather than only the final answer—which achieved state-of-the-art math problem-solving performance on the MATH dataset at the time. Comparative experiments showed the process-supervised reward model outperformed outcome supervision, and the gap widened as the number of candidate solutions per problem increased. The blog argues process supervision in math carries a negative alignment tax, being both safer and higher-performing.

## Practical use

Useful for understanding the experimental comparison between process and outcome supervision, the evaluation method (ranking candidate solutions by reward model and measuring final-answer accuracy), and a publicly released process supervision dataset for research on reward models and alignment.

## Evidence and limitations

Results were measured only in the MATH math domain, and the blog states it is unclear whether they generalize beyond math; the alignment advantage is the authors' opinion, and evaluation based on reward-model-ranked candidate accuracy does not reflect general capability.

[Source](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision)
