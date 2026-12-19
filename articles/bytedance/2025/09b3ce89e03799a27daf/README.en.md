# BAGEL Technical Report: An Open-Source Unified Multimodal Foundation Model with Emergent Capability Analysis

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/e1cf68e6f66d3f04492b7b01c929ca812644bb90fa3803efd10581c80912e10c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-05-20

BAGEL is an open-source unified multimodal foundation model with 14B total parameters and 7B active, using a Mixture-of-Transformer-Experts (MoT) architecture where understanding and generation experts interact through shared self-attention; text uses next-token prediction and image generation uses Rectified Flow, with a SigLIP2 ViT encoder and a frozen FLUX VAE on the vision side. Initialized from Qwen2.5 LLM, it was trained in four stages (Alignment, PT with 2.5T tokens, CT with 2.6T tokens, SFT with 72.7B tokens) on over 5.1T tokens of interleaved multimodal data including text, image-text pairs, video, web data, and 500K reasoning-augmented samples. It outperforms specialized models like Qwen2.5-VL and InternVL2.5 on understanding benchmarks, scores 0.82 on GenEval (0.88 with an LLM rewriter), 0.52 on WISE (0.70 with Self-CoT), matches Step1X-Edit on GEdit-Bench, and scores 44.9 on its own IntelligentBench (55.3 with Self-CoT) versus Step1X-Edit's 14.9. Emergence analysis finds understanding, generation, basic editing, and intelligent editing reach 85% of peak performance at roughly 0.18T, 0.68T, 2.64T, and 3.61T tokens respectively, and the report demonstrates world-modeling capabilities like free-form image manipulation, world navigation, and multi-frame generation.

## Practical use

Offers reusable practical guidance on architecture choices (bottleneck-free Integrated Transformer vs external diffusion modules), interleaved data construction protocols (video inter-frame captioning distillation, caption-first web pipeline), and generation/understanding data mixing ratios and learning-rate tradeoffs. The capability emergence curves provide a quantitative reference for when complex multimodal reasoning appears, and code and weights are open-sourced for reproduction and follow-up research.

## Evidence and limitations

GenEval, WISE, GEdit-Bench, and IntelligentBench scores are largely auto-rated by GPT-4.1/GPT-4o, so subjectivity remains; IntelligentBench has only 350 samples (GPT-4o answered 318, Gemini 2.0 answered 349), making comparisons not fully aligned. The claimed emergence is based on historical checkpoint curves, which the authors note may produce spurious emergence signals; architecture ablations were run only at 1.5B scale, MoE/MoT advantages are clear mainly on generation MSE loss with small CE differences, and the report (dated September 2, 2025) is a snapshot that later versions may change.

[Source](https://arxiv.org/pdf/2505.14683)
