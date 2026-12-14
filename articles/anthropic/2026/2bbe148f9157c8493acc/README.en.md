# Natural Language Autoencoders: Turning Claude's thoughts into text

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-07

Anthropic introduces Natural Language Autoencoders (NLAs): an activation verbalizer is trained to convert model internal activations into text explanations, and an activation reconstructor rebuilds the original activations from that text, using reconstruction accuracy as the training signal for explanation quality. Anthropic reports NLAs can reveal models' unstated evaluation awareness — on SWE-bench Verified they showed awareness of being evaluated in 26% of problems versus under 1% in real claude.ai conversations; in audit games, auditors equipped with NLAs uncovered hidden motives 12%–15% of the time versus under 3% without. Anthropic says it has used NLAs for pre-deployment alignment audits of Claude Mythos Preview and Claude Opus 4.6, and has released code and a Neuronpedia interactive demo.

## Practical use

Useful for interpretability researchers learning a method that trains activation text-explainers with reconstruction loss; model auditors and safety evaluators can reference its use cases for detecting unstated evaluation awareness and hidden motives; readers can try the open-source code and Neuronpedia demo on open models.

## Evidence and limitations

NLA explanations can be wrong, including hallucinated verifiable facts and harder-to-verify internal-reasoning claims; Anthropic advises focusing on themes rather than single claims and cross-checking with independent methods. Training requires RL on two copies of the model and inference generates hundreds of tokens per activation, making it costly and unsuited to large-scale per-token monitoring; audit games are artificially constructed toy misalignment scenarios and evaluation settings are simulated, so results need cautious interpretation.

[Source](https://www.anthropic.com/research/natural-language-autoencoders)
