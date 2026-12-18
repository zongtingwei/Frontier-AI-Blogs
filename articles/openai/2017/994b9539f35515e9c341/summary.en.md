---
article_id: 994b9539f35515e9c341
source_content_hash: b1fde24148b37d449ec416ca06af54043a870f57cce3527ab6debd80dfece9de
source_summary_hash: fa1e8952c58a225c2631bb18c5919f6fe5cdd9415a1ee768c7bb8d3458da0f7f
generated_at: '2026-12-18T02:50:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: deep linear networks—as implemented using floating-point arithmetic—are
  not actually linear
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:50:07+00:00'
  input_hash: f29d85d1fdaabaf8d9f6be8a50d0066ec375ab3bf65838378431a3b0a3d8692e
---

# Nonlinear computation in deep linear networks

The post explains that float32 underflow maps numbers below roughly 1e-38 to zero near the smallest representable value, so a deep linear network that is theoretically equivalent to a single layer becomes effectively nonlinear in floating-point implementation. Because backpropagation cannot exploit this smallest-magnitude nonlinearity, the authors used evolution strategies (ES) to estimate gradients and trained the network to push activations small enough to enter the nonlinear regime, reaching over 99% training accuracy and 96.7% test accuracy on MNIST, versus 94% training and 92% test for the same linear network trained with ordinary backpropagation. At the time, the post mentioned the idea of extending the approach to recurrent networks and tasks like language modeling and translation.

## Practical use

It helps readers understand how underflow near zero in floating-point arithmetic introduces implicit nonlinearity, and notes that TensorFlow defaults to ftz=true (disabling denormals), which makes non-matrix-multiply operations implicitly nonlinear. It can serve as a reference when studying numerical precision and optimization methods such as ES, which does not require symbolic differentiation.

## Evidence and limitations

The experiments were limited at the time to MNIST and the authors' given network architecture, run in a float32 environment with underflow enabled. Whether denormals are enabled varies by hardware and framework, the effect depends on activations being controlled to a sufficiently small magnitude, and the extension to recurrent networks and other tasks was only a proposal in the post, without experimental evidence.

[Source](https://openai.com/index/nonlinear-computation-in-deep-linear-networks)
