---
article_id: 1175fcbd0a4ff6a33e18
source_content_hash: c735a195a5ff11c726126140a3a33694eed77a976c33c92ec717d333807a0821
source_summary_hash: 281fad53febacf73d8526ae8468b2bfd22a826fbb09b0d49762e17764c4e8524
generated_at: '2026-11-13T15:33:03+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we train a 16 million latent autoencoder on GPT-4 activations for 40
  billion tokens
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: feeaf832d73545ef6d64e45ab3d2e3550ffae40dbe00067cd9c643d1c0b3c6b5
---

# OpenAI Report: Scaling and Evaluating Sparse Autoencoders with TopK and 16 Million Latents on GPT-4

The report replaces L1 penalties with TopK, or k-sparse, activations to control sparsity directly, simplify tuning, and improve the reconstruction–sparsity trade-off, while using transposed encoder–decoder initialization and the AuxK auxiliary loss to prevent dead latents; without mitigation, up to 90% of latents could be dead, compared with only 7% in the largest, 16-million-latent autoencoder. Experiments on residual streams from GPT-2 small and GPT-4-family models found that converged loss L(N) decreases as a power law with latent count, fitted a joint scaling law for latent count n and sparsity k, and showed that larger underlying models require larger autoencoders to achieve the same MSE; four feature-quality measures—downstream loss, probe loss, precision and recall of N2G explanations, and sparsity of ablation effects—generally improved with autoencoder size. As a scaling demonstration, the team trained a 16-million-latent autoencoder on GPT-4 activations for approximately 40 billion tokens, reporting that downstream loss after replacing the residual stream corresponded to about 10% of GPT-4's pretraining compute and that zero-ablation fidelity was 98.2%; the report also compares Gated and ProLU activations, discusses Multi-TopK's progressive recovery property and dense solutions when k approaches d_model, and releases code, a GPT-2 small autoencoder suite, and a feature visualizer.

## Practical use

The report details large-scale sparse autoencoder training through TopK, AuxK, initialization, hyperparameters, and parallel systems, alongside multiple approaches to evaluating autoencoder quality for interpretability research. Its released code and visualization tools support reproduction and extension of the experiments.

## Evidence and limitations

Results are limited to GPT-2 small and GPT-4-family models, 64-token contexts, and selected network layers, with external applicability untested; probe metrics rely on strong assumptions about natural features and are noisy, while N2G explanations have limited expressive power. Dense solutions emerge and several trends break down as k approaches d_model, randomly sampled activations of most GPT-4 features still do not show sufficient monosemanticity, and the reported downstream-loss-to-compute ratio is an author-reported estimate rather than evidence of functional equivalence.

[Source](https://cdn.openai.com/papers/sparse-autoencoders.pdf)
