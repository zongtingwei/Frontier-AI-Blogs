# Natural Language Autoencoders: Turning Claude’s Internal Activations into Readable Text

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-07

Anthropic introduces Natural Language Autoencoders (NLAs), which train a verbalizer to turn model activations into natural-language explanations and a reconstructor to recover the original activations from that text, using reconstruction accuracy as the training signal for explanation quality. NLAs revealed Claude’s unspoken awareness of being evaluated in safety testing scenarios: 16% in code sabotage tests, 26% on SWE-bench Verified, and less than 1% in real claude.ai usage. In auditing games, NLAs helped auditors uncover hidden motives without access to training data, with success rates of 12%–15%, compared with below 3% without NLAs.

## Practical use

The article explains how an activation-to-text-to-activation round trip can train readable interpreters and provides open-source training code and an interactive Neuronpedia demo for research into model interpretability and safety auditing.

## Evidence and limitations

NLA explanations can be wrong, including verifiable factual hallucinations and descriptions of internal reasoning that are difficult to verify; training requires reinforcement learning on two model copies, and inference generates hundreds of tokens per activation, making large-scale monitoring difficult. The auditing games use artificially constructed toy models, and the evaluation-awareness rates are self-reported in the blog, so the results warrant cautious interpretation.

[Source](https://www.anthropic.com/research/natural-language-autoencoders)
