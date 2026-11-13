# Evaluating and mitigating discrimination in language model decisions

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-12-07

The research proposes a proactive method for assessing discrimination risk in language models: the model generates prompts covering 70 categories of social decision scenarios with systematically varied demographic information, and differences in model decisions are compared. Testing on Claude 2.0 showed bias or unfavorable treatment of certain groups in some scenarios without intervention, while carefully designed prompts significantly reduced these differences; the dataset and prompts are public and cover hypothetical uses not yet deployed.

## Practical use

Offers developers and policy researchers an approach for screening discrimination risk across scenarios, with reference designs for demographic contrast and prompt-intervention evaluation.

## Evidence and limitations

Evidence comes from simulated prompts and a specific model, and does not guarantee fairness in real financing, housing, or similar decisions. The authors explicitly do not support or allow models to be used for the high-stakes automated decisions studied.

[Source](https://www.anthropic.com/research/evaluating-and-mitigating-discrimination-in-language-model-decisions)
