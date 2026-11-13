---
article_id: 5edfbdd1919bd478e696
source_content_hash: a9086c1160e70d92c34e46239f32570f22f68ecf0b2a2f413652fb64649d9217
source_summary_hash: 6fa90cfb9b0a96f51a0e91efaa14cf05efbfac7aa10f664f2c5f559322cf3de0
generated_at: '2026-11-13T10:56:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our approach is based on convolutional autoregressive models and variational
  autoencoders.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:17+00:00'
  input_hash: dfa45490d02d06cf12b4202ba3facfcb3d6df7b91d8d565644b56c14841e0161
---

# Prediction and control with temporal segment models

The proposed method learns dynamics of complex nonlinear systems over temporal segments of states and actions, predicting distributions of future state trajectories from past states, past actions, and planned future actions, while learning a latent prior over action trajectories. It combines convolutional autoregressive models with variational autoencoders to represent uncertainty and the effects of contact, sensor noise, and actuation delay. The authors report long-horizon prediction capability and apply the model to differentiable trajectory optimization and model-based policy optimization.

## Practical use

Offers a modeling reference for research requiring long-horizon prediction and control, especially for jointly representing future trajectories, uncertainty, and action priors.

## Evidence and limitations

Only an abstract is available, with no specific systems, prediction errors, sample-efficiency numbers, or concrete experiments, so actual control performance and applicability boundaries cannot be assessed.

[Source](https://openai.com/index/prediction-and-control-with-temporal-segment-models)
