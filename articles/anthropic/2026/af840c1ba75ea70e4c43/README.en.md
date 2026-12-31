# Returning to the neuron basis for interpretability, part 1: Answering three objections

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

The blog post answers three objections to studying language models at the neuron level by reading each MLP neuron's output vector via the J-lens (the tokens it promotes), and validating hypotheses with interventions such as ablation and cross-layer injection of output vectors. It finds that a single activation adds two unrelated concepts at once (type 3) in about 1% or fewer of cases, with 35 such neurons identified across four models (8B to 32B parameters); neuron output vectors keep roughly the same meaning across most layers, with conceptual changes over depth mostly due to later neurons adding new facets; and in Llama-3.1-8B-Instruct, tracing 18 facts, removing one fact typically required ablating 44 to 273 neurons, but deleting interpretable neurons related to the fact sufficed to change the answer.

## Practical use

It offers a practical method for interpreting single neurons using J-lens readouts, J-share classification, and intervention tests, useful for locating where facts are stored and for designing model editing and unlearning approaches—for example, it notes that editing methods targeting mid-layer subject tokens miss book-to-author facts.

## Evidence and limitations

Results cover only four models from 8B to 32B parameters with no scaling study; J-lens readout is only a proxy for interpretability with known weaknesses; intervention tests show neurons are necessary but not sufficient conditions. The work is mechanistic analysis with reference value and cannot be directly generalized to all models or tasks.

[Source](https://alignment.anthropic.com/2026/neuron-basis-theory)
