---
article_id: 1d3eaf952972a3e1b75a
source_content_hash: 216a59b364a0deeee1b8faf88b341d805fbdf88b578b6f040ba9506a478d837c
source_summary_hash: 2a483e2fc11d4c07988e12871da7a918fdc59d586650eee634f7a297c955a835
generated_at: '2026-11-13T15:28:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we train a 16 million latent autoencoder on GPT-4 activations for 40
  billion tokens
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 392ee45b7804df4839fa07f7ad943eee4ec3176b876ba0b4077ec20dce4ce189
---

# Scaling and Evaluating Sparse Autoencoders: Training Methods and Evaluation

The report presents a reliable method for training very wide, highly sparse autoencoders (SAEs) to extract interpretable features from language-model residual-stream activations without supervision: TopK activation directly controls sparsity k instead of using an L1 penalty, avoiding activation shrinkage and improving the reconstruction–sparsity frontier, while initializing the encoder with the decoder transpose and using an AuxK auxiliary loss to model reconstruction errors with the top 512 dead latents reduces dead latents from as much as 90% without mitigation to 7% in the largest autoencoder. Experiments on GPT-2 small and GPT-4-family residual streams find that MSE follows a joint power law in latent count n and active-latent count k, tokens required for convergence grow approximately as n^0.6–0.65, and larger underlying models require larger autoencoders to reach the same MSE; four quality measures generally improve with autoencoder scale: downstream loss expressed as equivalent pretraining compute, probe loss for recovering known features across 61 binary-classification datasets, precision and recall of N2G explanations, and sparsity of ablations’ effects on downstream logits. The authors also train a 16-million-latent autoencoder on GPT-4 activations for 40 billion tokens and release code, a suite of GPT-2 small autoencoders, and feature-visualization tools.

## Practical use

The reusable TopK, AuxK, and initialization recipe, explicit scaling-law parameters, and multiple quality metrics can guide SAE scale and hyperparameter choices for large-model interpretability research. The released code and visualization tools support direct exploration of GPT-2 small features.

## Evidence and limitations

TopK requires exactly k latents per token, and as k approaches d_model, dense-latent solutions emerge, scaling laws fail, and metric trends break down; all experiments use 64-token contexts, potentially missing GPT-4’s most interesting behavior, while probe metrics are noisy and depend on strong assumptions about natural feature types, and N2G explanations capture only simple patterns. Many randomly sampled activations in the GPT-4 autoencoders remain insufficiently monosemantic, and compute constraints prevented the 16M autoencoder from reaching convergence, so it was excluded from the consistent L(N) series.

[Source](https://arxiv.org/pdf/2406.04093)
