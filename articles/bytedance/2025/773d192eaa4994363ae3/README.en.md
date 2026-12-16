# Seed1.5-VL Technical Report

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/6fb508fd7e56b8c010b760216ea976f7b7a2051279a5d7fc5e4cd6fcf0e29105.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-23

ByteDance's Seed team introduces Seed1.5-VL, a vision-language foundation model combining a 532M-parameter Seed-ViT vision encoder, an MLP adapter, and an MoE language model with ~20B activated parameters. Pretraining used 3 trillion multimodal tokens across OCR, grounding and counting, 3D spatial understanding, video, STEM, and GUI data, with reported power-law/log-linear scaling relationships between training loss and downstream metrics; post-training combines SFT, RLHF, reinforcement learning with verifiable rewards (RLVR), and rejection-sampling fine-tuning in an iterative mixture. Evaluation reports state-of-the-art results on 38 of 60 public benchmarks (e.g., MMMU 77.9, MathVista 85.6, DocVQA 96.9), and the model surpasses OpenAI CUA and Claude 3.7 Sonnet on GUI agent tasks (ScreenSpot Pro 60.9, OSWorld 36.7%) and games. The report also covers training infrastructure (hybrid parallelism, load balancing) and limitations in long video and reasoning.

## Practical use

Provides a referenceable end-to-end engineering recipe for building vision-language models: three-stage vision encoder pretraining, native-resolution and dynamic-frame-rate video encoding, data rebalancing for rare visual concepts, scaling-law analysis, hybrid RLHF/RLVR reward design, and training system optimization, useful for multimodal model development and evaluation design.

## Evidence and limitations

Conclusions rest on the report's own claims: most comparison scores were self-collected via APIs in April 2025 and some benchmarks are not comparable; many public benchmarks are near saturation, and on an internal benchmark Seed1.5-VL's total score (59.3) still trails Gemini 2.5 Pro (61.6). The report acknowledges clear weaknesses in irregular object counting, 3D spatial reasoning, combinatorial search, multi-image reasoning, and hallucination, and benchmark scores do not reflect real-world application performance.

[Source](https://arxiv.org/pdf/2505.07062)
