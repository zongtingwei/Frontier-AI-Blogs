---
article_id: 773d192eaa4994363ae3
source_content_hash: 115d63e03cbb2f788b0a872649ccd6339941fe0f704ea079164dbac3bca60b2e
source_summary_hash: 5a08a49e5e56a6e9f1ab71ba968e4d4fe95ab70ccde67cd1140abea1fbaf4b5b
generated_at: '2026-12-16T04:07:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "achieving the state-of-the-art performance on 38 out\n           \
  \                              of 60 public benchmarks"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:50+00:00'
  input_hash: ff42885f208bd907eaf501f1865e20db12d2e9bbed9159d6c4996326db02a41c
---

# Seed1.5-VL Technical Report

ByteDance's Seed team introduces Seed1.5-VL, a vision-language foundation model combining a 532M-parameter Seed-ViT vision encoder, an MLP adapter, and an MoE language model with ~20B activated parameters. Pretraining used 3 trillion multimodal tokens across OCR, grounding and counting, 3D spatial understanding, video, STEM, and GUI data, with reported power-law/log-linear scaling relationships between training loss and downstream metrics; post-training combines SFT, RLHF, reinforcement learning with verifiable rewards (RLVR), and rejection-sampling fine-tuning in an iterative mixture. Evaluation reports state-of-the-art results on 38 of 60 public benchmarks (e.g., MMMU 77.9, MathVista 85.6, DocVQA 96.9), and the model surpasses OpenAI CUA and Claude 3.7 Sonnet on GUI agent tasks (ScreenSpot Pro 60.9, OSWorld 36.7%) and games. The report also covers training infrastructure (hybrid parallelism, load balancing) and limitations in long video and reasoning.

## Practical use

Provides a referenceable end-to-end engineering recipe for building vision-language models: three-stage vision encoder pretraining, native-resolution and dynamic-frame-rate video encoding, data rebalancing for rare visual concepts, scaling-law analysis, hybrid RLHF/RLVR reward design, and training system optimization, useful for multimodal model development and evaluation design.

## Evidence and limitations

Conclusions rest on the report's own claims: most comparison scores were self-collected via APIs in April 2025 and some benchmarks are not comparable; many public benchmarks are near saturation, and on an internal benchmark Seed1.5-VL's total score (59.3) still trails Gemini 2.5 Pro (61.6). The report acknowledges clear weaknesses in irregular object counting, 3D spatial reasoning, combinatorial search, multi-image reasoning, and hallucination, and benchmark scores do not reflect real-world application performance.

[Source](https://arxiv.org/pdf/2505.07062)
