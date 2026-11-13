# Language models (mostly) know what they know

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-07-11

The study distinguishes two forms of self-evaluation: P(True), judging the probability that a generated answer is correct, and P(IK), predicting whether one can answer a question without relying on specific candidates. In suitable formats, larger models are well calibrated on multiple-choice and true/false questions, and referencing multiple of their own samples improves answer evaluation; P(IK) partially generalizes across tasks and rises with relevant material or math prompts, but calibration on new tasks remains difficult.

## Practical use

Provides reference for designing answer confidence, self-check processes, and research toward more honest models, and helps distinguish answer-level correctness from question-level answerability.

## Evidence and limitations

Performance depends on task and input format, and P(IK) calibrates poorly on new tasks; the results do not mean models always recognize their own errors, nor prove reliable honesty has been achieved.

[Source](https://www.anthropic.com/research/language-models-mostly-know-what-they-know)
