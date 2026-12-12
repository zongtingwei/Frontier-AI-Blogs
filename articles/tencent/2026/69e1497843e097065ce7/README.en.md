# HunyuanImage 3.0 Technical Report: An Open-Source Image Generation Model Unifying Multimodal Understanding and Generation

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/76bff23c08cfa4b86beb19ae89b9d81bb57590915c41744111194b79c506e4d8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-26

Tencent Hunyuan's HunyuanImage 3.0 is a native multimodal model that unifies understanding and generation within an autoregressive framework, with its image-generation module open-sourced. Built on the Hunyuan-A13B MoE backbone (over 80B total parameters, ~13B activated per token), it connects a pretrained vision encoder and VAE, predicts text tokens autoregressively while modeling image tokens with diffusion, and introduces generalized causal attention, generalized 2D RoPE, automatic resolution prediction, and native chain-of-thought training. From over 10B raw images, a three-stage filtering pipeline retains nearly 5B training images, supported by a bilingual hierarchical captioning system, compositional caption synthesis, and a bidirectional verification pipeline using OCR and named-entity agents. Training proceeds in four progressive stages (256px to 1024px); post-training uses SFT, two-stage DPO, MixGRPO, SRPO, and the team's own ReDA reinforcement learning, with MeanFlow distillation reducing NFE to 4–8 steps and TMP pruning compressing the model to 20B parameters deployable on a single 24GB RTX 4090. Evaluation introduces the LLM/MLLM-based structured semantic alignment metric SSAE (500 prompts, 3500 keypoints); GSB human evaluation shows a 14.10% win rate over HunyuanImage 2.1, and 1.17%, 2.64%, and 5.00% over Seedream 4.0, Nano Banana, and GPT-Image respectively, while MoE experts are found to specialize by modality as layers deepen.

## Practical use

Useful for understanding data cleaning and captioning pipelines, hybrid attention and positional encoding designs, multi-stage post-training and distillation-based compression, and structured-semantic-point evaluation methods like SSAE; it serves as an engineering reference for building open-source text-to-image systems or designing multimodal evaluation metrics.

## Evidence and limitations

The report is official self-reported results: GSB win rates are based on single-inference comparisons across ~1000 prompts and 100+ evaluators, and SSAE depends on a specific MLLM judge, so neither amounts to a general performance conclusion. The released version covers text-to-image only (image-to-image editing training was still in progress), and the distilled/pruned compressed model targets competitive rather than lossless quality.

[Source](https://arxiv.org/pdf/2509.23951)
