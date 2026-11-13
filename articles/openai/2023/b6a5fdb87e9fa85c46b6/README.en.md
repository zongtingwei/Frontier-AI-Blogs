# Improving mathematical reasoning with process supervision

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-05-31

The study compares process supervision, which evaluates each reasoning step, with outcome supervision, which evaluates only final results, using reward models tested on the MATH dataset. Multiple candidate solutions are generated per problem and the reward model picks the highest-ranked answer; the reported final-answer accuracy is higher with process supervision, and the advantage grows as more candidates are generated. The process supervision data is released, and the authors argue step-level feedback encourages reasoning that humans endorse and can inspect more easily.

## Practical use

Useful as a reference for filtering math solutions and training reward models, especially for comparing the benefits of step-level versus final-answer labeling.

## Evidence and limitations

The conclusions come from math tasks and multi-candidate selection, so they do not directly extend to single-generation performance or cross-domain gains; human-endorsed reasoning also does not prove the model is fully aligned.

[Source](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision)
