---
article_id: fb0d039544656da9a6c3
source_content_hash: 5ae949ac289b572555bed37111a9b70dd9a51a7341ad765982f4918b68a598e7
source_summary_hash: 42bf19aa26526a10cf006adb8b387652c297179d92014f7ab6d063bae90ec846
generated_at: '2026-11-16T15:49:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we train and release an open suite of JumpReLU sparse autoencoders
  (SAEs) and skip-transcoders on all layers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:50+00:00'
  input_hash: 36800dea9ff7beaeed7118e6603e05e255e44c024e7cae69a211f3590a6cfeff
---

# Gemma Scope 2 Technical Paper

Google released Gemma Scope 2 on 2025-09-16: an open suite of JumpReLU sparse autoencoders (SAEs), skip transcoders, and multi-layer models (weakly causal crosscoders and cross-layer transcoders) covering all layers and sublayers of Gemma 3 models from 270M to 27B, released on HuggingFace under CC-BY-4.0 for interpretability and circuit-level research. SAEs are trained on Gemma 3 pretraining-distribution text, with instruction-tuned-model SAEs initialized from corresponding pretrained SAEs and fine-tuned on model rollouts based on open user prompt datasets (OpenAssistant/oasst1, LMSYS-Chat-1M); methods include a quadratic L0 penalty, direct frequency penalties, and end-to-end (KL-regularized) fine-tuning. Multi-layer models are initialized via a prefix-deduplication strategy from single-layer weights, with sparse kernels and extreme model sharding reducing FLOPs from O(layers²) to roughly O(layers). Evaluations use delta LM loss and FVU for the sparsity-fidelity tradeoff and an automated interpretability system for latents: low-frequency latents are more interpretable; cross-layer transcoders with affine skip connections outperform single-layer transcoders without skip in attribution-graph sparsity and FVU; high-frequency (>10%) latents can be fully eliminated via dense penalties. The report also lists open questions including jailbreak detection, hallucination and unfaithful chain-of-thought analysis, steering comparisons, and SAE red-teaming.

## Practical use

Provides interpretability researchers with open SAE/transcoder weights and tools for every layer and sublayer across the Gemma 3 family, usable directly for circuit analysis, latent visualization, model behavior debugging, and the applications listed in Section 5 such as jailbreak detection and hallucination analysis. The training and initialization strategies (e.g., initializing multi-layer models from single-layer ones, BatchTopK-to-JumpReLU inference) also serve as reference for teams training their own SAEs.

## Evidence and limitations

The report notes there is no accepted reliable metric for SAE quality; evaluation relies on delta LM loss, FVU, and an automated interpretability system rather than human assessment, and defaults to Gemma 3 pretraining-distribution data. Models are trained for Gemma 3, so applicability to other models is unverified, and the listed safety applications are research suggestions without demonstrated real-world effectiveness.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf)
