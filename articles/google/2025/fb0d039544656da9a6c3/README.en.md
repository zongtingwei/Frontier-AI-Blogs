# Gemma Scope 2 Technical Paper

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/016cfde402faa58702b7cc47cfd606ec05253bd6f4c281e6a6c087a4d28cdccd.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-16

Google released Gemma Scope 2 on 2025-09-16: an open suite of JumpReLU sparse autoencoders (SAEs), skip transcoders, and multi-layer models (weakly causal crosscoders and cross-layer transcoders) covering all layers and sublayers of Gemma 3 models from 270M to 27B, released on HuggingFace under CC-BY-4.0 for interpretability and circuit-level research. SAEs are trained on Gemma 3 pretraining-distribution text, with instruction-tuned-model SAEs initialized from corresponding pretrained SAEs and fine-tuned on model rollouts based on open user prompt datasets (OpenAssistant/oasst1, LMSYS-Chat-1M); methods include a quadratic L0 penalty, direct frequency penalties, and end-to-end (KL-regularized) fine-tuning. Multi-layer models are initialized via a prefix-deduplication strategy from single-layer weights, with sparse kernels and extreme model sharding reducing FLOPs from O(layers²) to roughly O(layers). Evaluations use delta LM loss and FVU for the sparsity-fidelity tradeoff and an automated interpretability system for latents: low-frequency latents are more interpretable; cross-layer transcoders with affine skip connections outperform single-layer transcoders without skip in attribution-graph sparsity and FVU; high-frequency (>10%) latents can be fully eliminated via dense penalties. The report also lists open questions including jailbreak detection, hallucination and unfaithful chain-of-thought analysis, steering comparisons, and SAE red-teaming.

## Practical use

Provides interpretability researchers with open SAE/transcoder weights and tools for every layer and sublayer across the Gemma 3 family, usable directly for circuit analysis, latent visualization, model behavior debugging, and the applications listed in Section 5 such as jailbreak detection and hallucination analysis. The training and initialization strategies (e.g., initializing multi-layer models from single-layer ones, BatchTopK-to-JumpReLU inference) also serve as reference for teams training their own SAEs.

## Evidence and limitations

The report notes there is no accepted reliable metric for SAE quality; evaluation relies on delta LM loss, FVU, and an automated interpretability system rather than human assessment, and defaults to Gemma 3 pretraining-distribution data. Models are trained for Gemma 3, so applicability to other models is unverified, and the listed safety applications are research suggestions without demonstrated real-world effectiveness.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf)
