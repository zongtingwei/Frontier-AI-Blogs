# Natural Language Autoencoders: Turning Claude's thoughts into text

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-07

Natural Language Autoencoders (NLA) use one model to convert Claude's internal activations into text explanations and another to reconstruct the activations from those explanations, with reconstruction quality as the training signal. Anthropic applied NLA to detect unstated evaluation awareness and investigate training gaming and language anomalies; in audit games with planted hidden motivations, auditors equipped with NLA succeeded 12–15% of the time versus below 3% for controls. Code and demo resources for some open models were released.

## Practical use

Provides a readable activation-analysis method for interpretability and safety auditing research, suited to generating investigation leads that can be checked against independent evidence about model behavior.

## Evidence and limitations

Text explanations can hallucinate, and accurate reconstruction does not guarantee each internal motivation is truthfully explained. Audit games are simplified experiments, and training and inference costs limit word-level analysis and large-scale monitoring.

[Source](https://www.anthropic.com/research/natural-language-autoencoders)
