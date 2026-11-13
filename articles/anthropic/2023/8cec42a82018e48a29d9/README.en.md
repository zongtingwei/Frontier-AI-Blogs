# Evaluating Moral Self-Correction in Large Language Models

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/5a13cc496e3c647ac43163e402d3ad993521f62e34530485948608b332e06487.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-02-18

The report investigates whether dialogue models trained with reinforcement learning from human feedback (RLHF) can reduce bias in response to natural-language instructions, comparing models from 810M to 175B parameters and 50–1,000 training steps under direct-answer, debiasing-instruction, and additional chain-of-thought conditions on BBQ social-stereotype questions, Winogender occupational gender pronouns, and an adapted law-school course admissions scenario. Self-correction begins to appear around 22B parameters among the tested models: after 800 training steps, the 175B model's aggregate bias score on ambiguous BBQ contexts falls by about 43% with instructions and about 84% with additional chain-of-thought, while occupational-pronoun prompts can move the correlation between female-pronoun probability and occupational gender statistics close to zero or one, with additional RLHF training having little clear effect on that correlation. The admissions experiment varies only race while holding other information fixed to compare recommended admission probabilities, and the 175B model reaches the measured group parity after about 600 steps with instructions or 200 steps with chain-of-thought, but further training shifts it toward favoring Black students, showing that steerability does not ensure stable fairness and that these conclusions remain limited to a few benchmarks in a US English-language context.

## Practical use

The report offers a framework for jointly examining model size, RLHF training duration, and prompting in bias evaluations. Its counterfactual comparisons can inform assessments that consider bias reduction, overcorrection, and task accuracy together rather than judging fairness from a single correlation coefficient.

## Evidence and limitations

These results measure output changes under specific prompts and do not demonstrate general moral judgment or actual reductions in social harm; the admissions experiment compares only Black and White applicants, does not cover implicit or multidimensional discrimination, and does not support use in real admissions decisions. Prompt sensitivity was not systematically tested, additional RLHF training may reduce output diversity and make correlation estimates noisy, and cross-language and cross-cultural generalization remain unverified.

[Source](https://arxiv.org/pdf/2302.07459)
