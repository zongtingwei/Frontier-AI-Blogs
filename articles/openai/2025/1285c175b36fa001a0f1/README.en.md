# Understanding neural networks through sparse circuits

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-13

OpenAI's blog describes a new approach to training interpretable models: on a GPT-2-style language model architecture, the vast majority of weights are forced to zero so each neuron connects to only a few neurons in the next layer, making internal computation more disentangled. On a set of hand-designed simple algorithmic tasks, the team pruned models down to the minimal circuits still capable of the task and examined their complexity, finding that larger and sparser models yield simpler and more capable circuits. For example, in a task predicting the type of closing quote for Python strings, the most interpretable model contained a circuit using only 5 residual channels, 2 MLP neurons in layer 0, and a few attention channels in layer 10, with these connections both sufficient and necessary. The blog notes that sparse models train inefficiently, and suggests future work could extract sparse circuits from dense models or improve training techniques.

## Practical use

Helps readers understand how mechanistic interpretability differs from chain-of-thought interpretability, and the concrete method of introducing sparsity during training to make circuits easier to read, along with the evaluation approach (pruning circuits to a minimal sufficient set) and example circuits such as quote matching and variable binding—useful for understanding research route choices and frontier progress in interpretability.

## Evidence and limitations

Experiments use sparse models far smaller than frontier models, and most of the models' computation remains unexplained. The blog explicitly states these findings do not guarantee the method scales to stronger systems, and circuits for complex behaviors like variable binding admit only partial, predictive explanations.

[Source](https://openai.com/index/understanding-neural-networks-through-sparse-circuits)
