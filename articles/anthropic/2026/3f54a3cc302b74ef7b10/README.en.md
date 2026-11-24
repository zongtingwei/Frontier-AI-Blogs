# Returning to the Neuron Basis for Interpretability, Part 2: Using Neurons for Safety Applications

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

An Anthropic blog post describes using MLP neurons directly in open-weight models, with no extra training or labeling, as detection and steering tools. Neurons reached AUROC 0.903 on concept detection, outperforming text search and sparse autoencoder baselines; zero-shot neuron probes beat text search on most of 16 safety benchmarks, sometimes approaching probes trained on labeled data, and neuron steering matched trained steering vectors (21% elicitation rate). Comparing neurons between fine-tuned and base models enabled blind auditing (75% accuracy vs 40% from outputs alone), and 14 of 23 WMDP-cyber unlearning checkpoints still ranked the correct answer first under cloze scoring, suggesting most unlearning methods conceal rather than delete knowledge.

## Practical use

Shows how label-free interpretability can support rapid response to new harm categories, auditing backdoor trigger words in fine-tuned models, and assessing whether unlearning truly removes knowledge, with concrete experimental data and baselines for concept detection, safety classification, model auditing, and unlearning checkpoint analysis.

## Evidence and limitations

Results come mainly from short fine-tunes and LoRA on open models like Llama-3.1-8B-Instruct, not full post-training. Neuron selection relies on Claude reading descriptions and readouts, activations on benign same-topic text could not be checked, zero-shot probes lagged clearly on WMDP-cyber safety news (AUROC 0.49 vs 0.95 with 40 labels), and the unlearning conclusion covers only the 23 checkpoints examined.

[Source](https://alignment.anthropic.com/2026/neuron-basis-applications)
