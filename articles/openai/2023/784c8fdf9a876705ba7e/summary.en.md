---
article_id: 784c8fdf9a876705ba7e
source_content_hash: 73ffc05bb9f10cd2331b3470409e1b996382b16dad85ce089cba9b8ac76abee0
source_summary_hash: 7df4f9e1770cdc15200494be1e6e97ab7209005e6893eca458f938e62dc04de8
generated_at: '2026-12-18T02:48:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We use GPT‑4 to automatically write explanations for the behavior of
  neurons in large language models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:52+00:00'
  input_hash: 8d7a81b0c1ed178f4f7e35b6803b907ad4e188f4ab8ae18be684cd5d6b6e30f2
---

# Language models can explain neurons in language models

OpenAI used GPT-4 to automatically generate natural language explanations of neuron behavior in large language models and to score explanation quality, covering all 307,200 neurons in GPT-2. The team found over 1,000 neurons with explanations scoring at least 0.8, and showed that scores can be improved by having GPT-4 iterate on counterexamples, using a larger explaining model, and changing the activation function of the model being explained.

## Practical use

Readers get a scalable automated interpretability workflow, plus the open-source GPT-2 neuron explanation dataset, visualization tools, and explanation/scoring code based on public models, which they can use to improve explanation generation or explore internal model computation.

## Evidence and limitations

OpenAI explicitly notes that most explanations score poorly and GPT-4's explanations still fall short of human ones. The method only explains neuron responses to raw text inputs, not downstream effects or the mechanisms producing behavior; high-scoring explanations may fail on out-of-distribution text; it captures only correlations, is computationally expensive, and remains far from detecting behaviors like dishonesty.

[Source](https://openai.com/index/language-models-can-explain-neurons-in-language-models)
