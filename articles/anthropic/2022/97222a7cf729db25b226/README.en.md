# Red teaming language models to reduce harms: methods, scaling behaviors, and lessons learned

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-08-22

The study compares red-teaming performance across four types of language models at 2.7B, 13B, and 52B parameters: plain models, prompt-guided models, rejection-sampling models, and RLHF models. RLHF models become harder to successfully attack as they scale, a trend the other types do not show; the study releases data from 38,961 red-team attacks and describes the testing process, statistics, and uncertainty, covering offensive language as well as more subtle nonviolent unethical outputs.

## Practical use

Provides data and methodology for designing red-teaming efforts, analyzing scaling effects of different safety training methods, and building comparable testing protocols.

## Evidence and limitations

Conclusions are limited to the models, attack process, and harm definitions used in the study; being harder for red teams to break does not mean the models have no harmful behavior, and the summary does not give complete success rates per attack type.

[Source](https://www.anthropic.com/research/red-teaming-language-models-to-reduce-harms-methods-scaling-behaviors-and-lessons-learned)
