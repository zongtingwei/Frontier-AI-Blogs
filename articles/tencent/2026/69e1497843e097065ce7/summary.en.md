---
article_id: 69e1497843e097065ce7
source_content_hash: a4336c854cffc2bdcbd52c45dd4e43e596c582f9e55536b30ee748d8afeee1e6
source_summary_hash: 224ace50f88a8d597eac9ae061686f97e6a44222977438f489c71c3a384ffc68
generated_at: '2026-12-11T03:21:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a Mixture-of-Experts (MoE) model comprising over 80 billion parameters
  in total, with 13 billion parameters activated
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:33+00:00'
  input_hash: e87752d5bca65d41126763fe28ea31431507aa54a83f876121c8fcf4c856a76f
---

# HunyuanImage 3.0 Technical Report: An Open-Source Image Generation Model Unifying Multimodal Understanding and Generation

Tencent Hunyuan's HunyuanImage 3.0 is a native multimodal model that unifies understanding and generation within an autoregressive framework, with its image-generation module open-sourced. Built on the Hunyuan-A13B MoE backbone (over 80B total parameters, ~13B activated per token), it connects a pretrained vision encoder and VAE, predicts text tokens autoregressively while modeling image tokens with diffusion, and introduces generalized causal attention, generalized 2D RoPE, automatic resolution prediction, and native chain-of-thought training. From over 10B raw images, a three-stage filtering pipeline retains nearly 5B training images, supported by a bilingual hierarchical captioning system, compositional caption synthesis, and a bidirectional verification pipeline using OCR and named-entity agents. Training proceeds in four progressive stages (256px to 1024px); post-training uses SFT, two-stage DPO, MixGRPO, SRPO, and the team's own ReDA reinforcement learning, with MeanFlow distillation reducing NFE to 4–8 steps and TMP pruning compressing the model to 20B parameters deployable on a single 24GB RTX 4090. Evaluation introduces the LLM/MLLM-based structured semantic alignment metric SSAE (500 prompts, 3500 keypoints); GSB human evaluation shows a 14.10% win rate over HunyuanImage 2.1, and 1.17%, 2.64%, and 5.00% over Seedream 4.0, Nano Banana, and GPT-Image respectively, while MoE experts are found to specialize by modality as layers deepen.

## Practical use

Useful for understanding data cleaning and captioning pipelines, hybrid attention and positional encoding designs, multi-stage post-training and distillation-based compression, and structured-semantic-point evaluation methods like SSAE; it serves as an engineering reference for building open-source text-to-image systems or designing multimodal evaluation metrics.

## Evidence and limitations

The report is official self-reported results: GSB win rates are based on single-inference comparisons across ~1000 prompts and 100+ evaluators, and SSAE depends on a specific MLLM judge, so neither amounts to a general performance conclusion. The released version covers text-to-image only (image-to-image editing training was still in progress), and the distilled/pruned compressed model targets competitive rather than lossless quality.

[Source](https://arxiv.org/pdf/2509.23951)
