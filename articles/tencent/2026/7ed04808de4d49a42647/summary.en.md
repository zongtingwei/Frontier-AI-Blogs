---
article_id: 7ed04808de4d49a42647
source_content_hash: 85d15dbe479ff402c8b74fc48bdeac09749b4afb7df31fc300fa3d8e96e902da
source_summary_hash: e12e783361fbfd74c343a565525e5433de2a57ae50a1cb40ebcdb45532a6865e
generated_at: '2026-11-16T12:54:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 实现了 1.25-bit 极致量化。该版本仅需约 440MB 存储空间即可部署
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:06+00:00'
  input_hash: 66d0fff0db7fb4cff704038958df67dffaea261494f1a52db41ab323e3570dff
---

# Hy-MT2 Multilingual Translation Model Family: Architecture, Training, and Evaluation

The blog introduces Tencent Hunyuan's Hy-MT2 translation model family (Hy-MT2-1.8B, 7B, and 30B-A3B, spanning MoE and dense architectures), supporting translation among 33 languages. Training combines roughly 1T tokens of MT-oriented mid-training with Family-Centric Post-training (RG-OPD, family-specific RL, Cross-family OPD), plus quantization from FP16 down to 1.25-bit via AngelSlim's Sherry sparse ternary method. Official evaluations report Hy-MT2-30B-A3B surpassing Gemini 3.1 Pro^T on WMT25 GEMBA, and the 1.25-bit version needing about 440MB with 1.5x faster inference than 4-bit on Apple A15.

## Practical use

Useful for understanding its language-family-centric distillation and RL pipeline, the MQM five-dimension LLM-judge reward design, and the construction of its own benchmarks WildMTBench (2,000 samples), DomainMTBench (24,000 samples), and IFMTBench (7,344 samples); informs translation model selection and edge quantized deployment.

## Evidence and limitations

All performance comparisons are vendor-reported and not independently verified; benchmarks were built by the authors; Multi-IF multi-turn general instruction following trails some baselines; quantization gains were measured on specific hardware (Apple A15).

[Source](https://hunyuan.tencent.com/blog/100041)
