---
article_id: 784c8fdf9a876705ba7e
source_content_hash: e1ab7cf558255adee0f94be06950c22deea7ffc98eb3184c705ba040aecd2b4f
source_summary_hash: ceb4252ed24bfd26d424203b85bfd9102ff742720526dcd0cef639a829829478
generated_at: '2026-11-13T10:51:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We use GPT‑4 to automatically write explanations for the behavior of
  neurons in large language models
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: c37dd8c0b5e945e7d3d7b852d1e4f123d9f2ee5e69921485efbd51670e735147
---

# Language models can explain neurons in language models

OpenAI used GPT-4 to automatically generate and score natural-language explanations of neuron behavior, releasing explanations, scores, and tools for all 307,200 GPT-2 neurons. The research found that iteratively revising explanations, using more capable explainer models, and adjusting the subject model's activation functions improve scores, yet the vast majority of explanations still score low. The method describes relationships between input text and neuron activations and cannot yet reveal full computational mechanisms or reliably detect deception.

## Practical use

Provides reusable data and scoring tools for automated interpretability research, applicable to comparing explanation methods and locating hard-to-explain network regions.

## Evidence and limitations

Scoring relies on model judgment; high-scoring explanations may only describe correlations, cannot establish downstream effects, and may not generalize to out-of-distribution text. The method is computationally expensive.

[Source](https://openai.com/index/language-models-can-explain-neurons-in-language-models)
