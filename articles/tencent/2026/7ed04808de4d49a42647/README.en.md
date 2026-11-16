# Hy-MT2 Multilingual Translation Model Family: Architecture, Training, and Evaluation

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-21

The blog introduces Tencent Hunyuan's Hy-MT2 translation model family (Hy-MT2-1.8B, 7B, and 30B-A3B, spanning MoE and dense architectures), supporting translation among 33 languages. Training combines roughly 1T tokens of MT-oriented mid-training with Family-Centric Post-training (RG-OPD, family-specific RL, Cross-family OPD), plus quantization from FP16 down to 1.25-bit via AngelSlim's Sherry sparse ternary method. Official evaluations report Hy-MT2-30B-A3B surpassing Gemini 3.1 Pro^T on WMT25 GEMBA, and the 1.25-bit version needing about 440MB with 1.5x faster inference than 4-bit on Apple A15.

## Practical use

Useful for understanding its language-family-centric distillation and RL pipeline, the MQM five-dimension LLM-judge reward design, and the construction of its own benchmarks WildMTBench (2,000 samples), DomainMTBench (24,000 samples), and IFMTBench (7,344 samples); informs translation model selection and edge quantized deployment.

## Evidence and limitations

All performance comparisons are vendor-reported and not independently verified; benchmarks were built by the authors; Multi-IF multi-turn general instruction following trails some baselines; quantization gains were measured on specific hardware (Apple A15).

[Source](https://hunyuan.tencent.com/blog/100041)
