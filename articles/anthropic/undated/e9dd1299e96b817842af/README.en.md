# Unsupervised Elicitation

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The research proposes the Internal Coherence Maximization (ICM) algorithm, which searches for labels using logical consistency and mutual predictability between labels, then fine-tunes using only model-generated labels. Officially reported results: on Llama 3 tasks—math verification, common misconceptions, and preference reward modeling—the method matches dataset-label supervision and exceeds crowdsourced-label supervision. The team also trained a Haiku reward model and assistant, evaluated via Rewardbench and model preferences respectively.

## Practical use

A methodological reference for eliciting capabilities when reliable human labels are hard to obtain, showing an experimental path from unsupervised reward modeling to RL-trained assistants.

## Evidence and limitations

Cannot elicit skills not salient in the pretrained model or arbitrary personal preferences, and relies on many in-context examples, making it unsuitable for long inputs; assistant superiority is judged by preference models and still requires human task descriptions, and superhuman model alignment is not proven solved.

[Source](https://alignment.anthropic.com/2025/unsupervised-elicitation)
