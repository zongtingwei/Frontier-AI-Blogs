# Language models can explain neurons in language models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-05-09

OpenAI used GPT-4 to automatically generate and score natural-language explanations of neuron behavior, releasing explanations, scores, and tools for all 307,200 GPT-2 neurons. The research found that iteratively revising explanations, using more capable explainer models, and adjusting the subject model's activation functions improve scores, yet the vast majority of explanations still score low. The method describes relationships between input text and neuron activations and cannot yet reveal full computational mechanisms or reliably detect deception.

## Practical use

Provides reusable data and scoring tools for automated interpretability research, applicable to comparing explanation methods and locating hard-to-explain network regions.

## Evidence and limitations

Scoring relies on model judgment; high-scoring explanations may only describe correlations, cannot establish downstream effects, and may not generalize to out-of-distribution text. The method is computationally expensive.

[Source](https://openai.com/index/language-models-can-explain-neurons-in-language-models)
