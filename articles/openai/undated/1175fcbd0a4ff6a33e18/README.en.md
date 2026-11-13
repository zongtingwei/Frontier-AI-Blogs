# OpenAI Report: Scaling and Evaluating Sparse Autoencoders with TopK and 16 Million Latents on GPT-4

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/b6dc71ddd391811b0d1a47d5d4cb417e0539d271ac2c5adf87e2185f20bf1e6b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report replaces L1 penalties with TopK, or k-sparse, activations to control sparsity directly, simplify tuning, and improve the reconstruction–sparsity trade-off, while using transposed encoder–decoder initialization and the AuxK auxiliary loss to prevent dead latents; without mitigation, up to 90% of latents could be dead, compared with only 7% in the largest, 16-million-latent autoencoder. Experiments on residual streams from GPT-2 small and GPT-4-family models found that converged loss L(N) decreases as a power law with latent count, fitted a joint scaling law for latent count n and sparsity k, and showed that larger underlying models require larger autoencoders to achieve the same MSE; four feature-quality measures—downstream loss, probe loss, precision and recall of N2G explanations, and sparsity of ablation effects—generally improved with autoencoder size. As a scaling demonstration, the team trained a 16-million-latent autoencoder on GPT-4 activations for approximately 40 billion tokens, reporting that downstream loss after replacing the residual stream corresponded to about 10% of GPT-4's pretraining compute and that zero-ablation fidelity was 98.2%; the report also compares Gated and ProLU activations, discusses Multi-TopK's progressive recovery property and dense solutions when k approaches d_model, and releases code, a GPT-2 small autoencoder suite, and a feature visualizer.

## Practical use

The report details large-scale sparse autoencoder training through TopK, AuxK, initialization, hyperparameters, and parallel systems, alongside multiple approaches to evaluating autoencoder quality for interpretability research. Its released code and visualization tools support reproduction and extension of the experiments.

## Evidence and limitations

Results are limited to GPT-2 small and GPT-4-family models, 64-token contexts, and selected network layers, with external applicability untested; probe metrics rely on strong assumptions about natural features and are noisy, while N2G explanations have limited expressive power. Dense solutions emerge and several trends break down as k approaches d_model, randomly sampled activations of most GPT-4 features still do not show sufficient monosemanticity, and the reported downstream-loss-to-compute ratio is an author-reported estimate rather than evidence of functional equivalence.

[Source](https://cdn.openai.com/papers/sparse-autoencoders.pdf)
