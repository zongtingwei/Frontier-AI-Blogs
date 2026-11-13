# Scaling and Evaluating Sparse Autoencoders: Training Methods and Evaluation

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/af4f4901be724a4f1874b1dda311ecaea3c38dba3586bc61aec4b207b08a3352.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-06-06

The report presents a reliable method for training very wide, highly sparse autoencoders (SAEs) to extract interpretable features from language-model residual-stream activations without supervision: TopK activation directly controls sparsity k instead of using an L1 penalty, avoiding activation shrinkage and improving the reconstruction–sparsity frontier, while initializing the encoder with the decoder transpose and using an AuxK auxiliary loss to model reconstruction errors with the top 512 dead latents reduces dead latents from as much as 90% without mitigation to 7% in the largest autoencoder. Experiments on GPT-2 small and GPT-4-family residual streams find that MSE follows a joint power law in latent count n and active-latent count k, tokens required for convergence grow approximately as n^0.6–0.65, and larger underlying models require larger autoencoders to reach the same MSE; four quality measures generally improve with autoencoder scale: downstream loss expressed as equivalent pretraining compute, probe loss for recovering known features across 61 binary-classification datasets, precision and recall of N2G explanations, and sparsity of ablations’ effects on downstream logits. The authors also train a 16-million-latent autoencoder on GPT-4 activations for 40 billion tokens and release code, a suite of GPT-2 small autoencoders, and feature-visualization tools.

## Practical use

The reusable TopK, AuxK, and initialization recipe, explicit scaling-law parameters, and multiple quality metrics can guide SAE scale and hyperparameter choices for large-model interpretability research. The released code and visualization tools support direct exploration of GPT-2 small features.

## Evidence and limitations

TopK requires exactly k latents per token, and as k approaches d_model, dense-latent solutions emerge, scaling laws fail, and metric trends break down; all experiments use 64-token contexts, potentially missing GPT-4’s most interesting behavior, while probe metrics are noisy and depend on strong assumptions about natural feature types, and N2G explanations capture only simple patterns. Many randomly sampled activations in the GPT-4 autoencoders remain insufficiently monosemantic, and compute constraints prevented the 16M autoencoder from reaching convergence, so it was excluded from the consistent L(N) series.

[Source](https://arxiv.org/pdf/2406.04093)
