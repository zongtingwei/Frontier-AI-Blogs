---
article_id: 994b9539f35515e9c341
source_content_hash: 1f41af8c75bfa09c069d01e33134260ae1c9055dd3a8bde77b1685b18086352c
source_summary_hash: fc110a3c266f4b15f30fece6dbc058bb4e2424b1bd8a9cf57159cf3eac0b2f5e
generated_at: '2026-11-13T10:54:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Using ES we can indeed exploit the near-zero behavior of float32 as
  a computational nonlinearity.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:12+00:00'
  input_hash: 44f003a6e76b7bb771fc0f21242095ec7ab8bfba5c89c8a77d800fbce1006c7b
---

# Nonlinear Computation in Deep Linear Networks

The article shows that, under specific floating-point operations and extremely small numerical ranges, a theoretically linear deep network can exploit numerical effects like underflow to perform nonlinear computation. Because automatic differentiation struggles to capture these effects, the authors use evolution strategies to search parameters, letting activations enter float32's nonlinear near-zero region. They report MNIST test accuracy rising from 92% with backpropagation to 96.7% with this method, and training accuracy above 99%.

## Practical use

Reminds researchers to examine gaps between mathematical models and numerical implementations, and provides a concrete case for studying floating-point behavior, gradient-free optimization, and experimental reproducibility.

## Evidence and limitations

The results depend on extremely small activations and particular floating-point settings. MNIST results do not show general-task benefits; extensions such as language modeling remain speculative in the article.

[Source](https://openai.com/index/nonlinear-computation-in-deep-linear-networks)
