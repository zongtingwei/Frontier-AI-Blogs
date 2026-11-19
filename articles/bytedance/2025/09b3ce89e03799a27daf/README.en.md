# BAGEL Technical Report: An Open-Source Unified Multimodal Foundation Model and Analysis of Emerging Capabilities

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/f3bfc2f750c5426b2f50fdef42d39794d54a466daa2f21af657140e1605c6733.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-07-29

ByteDance Seed and collaborators released BAGEL, an open-source unified multimodal foundation model using a Mixture-of-Transformer-Experts (MoT) architecture with separate understanding and generation transformer experts that share self-attention without bottleneck connections. Text uses next-token prediction and visual generation uses rectified flow; it is initialized from Qwen2.5 LLM and SigLIP2 ViT on the understanding side and FLUX's VAE on the generation side, with 7B active parameters (14B total), pretrained on trillions of tokens of interleaved text, image, video, and web data across four stages (Alignment, PT, CT, SFT; PT ~2.5T tokens, CT ~2.6T). BAGEL outperforms unified models like Janus-Pro on understanding benchmarks (MME, MMMU), scores 0.82 on GenEval (0.88 with LLM rewriting), matches GEdit-Bench and Step1X-Edit, and scores 44.9 on its own IntelligentBench (rising to 55.3 with CoT), while WISE improves from 0.52 to 0.70 with CoT. The report observes emerging capabilities with scale: understanding and generation converge first (~0.18T and 0.68T tokens to reach 85% of peak), basic editing next (2.64T), and complex intelligent editing last (3.61T); removing ViT tokens drops intelligent editing by 16%.

## Practical use

Provides a complete open-source reference for building unified multimodal models: MoT architecture ablations showing it outperforms Dense and MoE variants, data construction protocols (inter-frame video caption distillation, web caption-first strategy, reasoning-enhanced data), the four-stage training recipe with data sampling ratios and learning-rate tradeoffs, and IntelligentBench for evaluating complex multimodal reasoning-editing.

## Evidence and limitations

Main results are self-reported; editing and reasoning scores on GenEval, IntelligentBench, RISEBench, and KRIS-Bench rely on GPT-4.1/GPT-4o auto-judging, introducing evaluator bias. The emergence conclusions use tokens-to-85%-of-peak as the metric, which the report itself acknowledges may reflect real capability non-linearly; architecture ablations were run only at 1.5B scale, and failure cases show IP generation, complex text rendering, and object swapping remain challenging. Dated July 2025, reflecting the official state at that time.

[Source](https://arxiv.org/pdf/2505.14683)
