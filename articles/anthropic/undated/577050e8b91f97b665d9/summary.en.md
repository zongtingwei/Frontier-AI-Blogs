---
article_id: 577050e8b91f97b665d9
source_content_hash: f35a0bc6fa4ba5b29d0755a8cb57aa2b1987d13bd1eb1975a1720dbc0b334f02
source_summary_hash: a73c7578334217f779e66af0818f979842af3230ec119c0225a77ab52f18da62
generated_at: '2026-11-13T10:51:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Overfitting corresponds to storing data points, rather than features,
  in superposition.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: bee012d09bb45beabe28cc8e90f3d17ebce72992658dd646e56d855ddd90e0ac
---

# Superposition, Memorization, and Double Descent

Training simple ReLU output-reconstruction models on limited data, the study found that under small-data conditions models store training samples in superposition, while with ample data they shift to representing generalizable features. The transition between the two strategies produces double descent, where test error rises then falls, observable across different hidden dimensions. Experiments also show more training epochs amplify the error peak, while higher weight decay may eliminate it.

## Practical use

Offers a visualizable mechanistic case for understanding memorization versus generalization, and encourages researchers to jointly examine data volume, model dimensionality, training duration, and regularization.

## Evidence and limitations

Conclusions come from highly sparse, normalized synthetic data and simplified models, with results sensitive to optimization settings; the authors explicitly did not show the explanation generalizes to real neural networks.

[Source](https://transformer-circuits.pub/2023/toy-double-descent/index.html)
