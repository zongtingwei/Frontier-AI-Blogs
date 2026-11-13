# Understanding neural networks through sparse circuits

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-13

The research forces most weights of a GPT-2-like language model architecture to zero during training, attempting to form more interpretable computational structures. The team extracted small circuits that still complete simple algorithmic tasks and, using quote matching, demonstrated traceable computation steps and failures after deleting key connections. Results show a capability-interpretability trade-off from sparsity at fixed scale, improved by larger model scale, while more complex behaviors currently admit only partial explanations.

## Practical use

Offers a train-time approach for shaping structure in mechanistic interpretability research and demonstrates how circuit pruning and connection deletion can test a local mechanism's role in a task.

## Evidence and limitations

The experimental models are far smaller than frontier models and much computation remains unexplained; sparse training has efficiency issues, and results on simple tasks do not guarantee extension to stronger systems or full explanation of complex behavior.

[Source](https://openai.com/index/understanding-neural-networks-through-sparse-circuits)
