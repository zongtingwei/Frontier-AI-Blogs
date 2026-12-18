# Language models can explain neurons in language models

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-05-09

OpenAI used GPT-4 to automatically generate natural language explanations of neuron behavior in large language models and to score explanation quality, covering all 307,200 neurons in GPT-2. The team found over 1,000 neurons with explanations scoring at least 0.8, and showed that scores can be improved by having GPT-4 iterate on counterexamples, using a larger explaining model, and changing the activation function of the model being explained.

## Practical use

Readers get a scalable automated interpretability workflow, plus the open-source GPT-2 neuron explanation dataset, visualization tools, and explanation/scoring code based on public models, which they can use to improve explanation generation or explore internal model computation.

## Evidence and limitations

OpenAI explicitly notes that most explanations score poorly and GPT-4's explanations still fall short of human ones. The method only explains neuron responses to raw text inputs, not downstream effects or the mechanisms producing behavior; high-scoring explanations may fail on out-of-distribution text; it captures only correlations, is computationally expensive, and remains far from detecting behaviors like dishonesty.

[Source](https://openai.com/index/language-models-can-explain-neurons-in-language-models)
