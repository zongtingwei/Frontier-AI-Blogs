---
article_id: bd2a7f12ec033efae496
source_content_hash: 49c8af5d19783534eb5ecd45219ee94365258611a209aa6adf41235a68527ed2
source_summary_hash: 7af10dd466ceb8461a034a8616ce3ddac9bf04d89e0513cc20fcfa481150f19d
generated_at: '2026-11-13T10:50:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We study empirical scaling laws for language model performance on the
  cross-entropy loss.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: 496fda9c8f6e87b3d687812afd192d183db5b20fa5d3ea8ac36f158e4687e844
---

# Scaling Laws for Neural Language Models

Measuring language model performance by cross-entropy loss, the research finds empirical power-law relationships between loss and model size, dataset size, and training compute, with some trends spanning more than seven orders of magnitude. Within broad ranges, architectural details such as width and depth matter little, and overfitting and training speed follow simple relations. From these laws, compute-efficient training at fixed budgets favors larger models, relatively modest data, and stopping before full convergence.

## Practical use

A research reference for understanding trade-offs among model size, data, and compute, and for planning training scale and stopping points under fixed budgets.

## Evidence and limitations

Only an abstract is provided, with no fitted equations, experimental configurations, or applicability boundaries; conclusions apply to cross-entropy and the studied range and do not directly generalize to all task-quality metrics.

[Source](https://openai.com/index/scaling-laws-for-neural-language-models)
