---
article_id: fafd703f15bda2e9dce8
source_content_hash: 2b39fa7dc7d36a11db5757971f34e32792da8d9ef3327332778eaba3d39a154b
source_summary_hash: 14ad216f14f000e1677df01d57da92835352c82f317f0ec3f7d436ea5be5218b
generated_at: '2026-11-16T15:51:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini 2.5 Pro is our most capable model yet, achieving SoTA performance
  on frontier coding and reasoning benchmarks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T16:00:42+00:00'
  input_hash: 63b07d578fa314f4b2fa5e0d00596a20cb65dbf72ed9e963899da4cf28fb89bb
---

# Gemini 2.5 Technical Report: Architecture, Evaluation, and Safety Analysis of the Gemini 2.X Model Family

The report introduces the Gemini 2.X family (2.5 Pro, 2.5 Flash, 2.0 Flash, 2.0 Flash-Lite): sparse MoE Transformers with native text, image, audio, and video input, 1M+ token context, and native tool use. The 2.5 series adds Thinking (reasoning at inference time with a configurable budget) via reinforcement learning, and smaller models use distillation training; the family is claimed to be the first trained on TPUv5p, with slice-level elastic fault tolerance and SDC detection. Gemini 2.5 Pro scores 88.0% on AIME 2025 (vs 17.5% for 1.5 Pro), 86.4% on GPQA (diamond), 74.2% on LiveCodeBench, 82.2% on Aider Polyglot, and 67.2% on SWE-bench Verified (multiple attempts), supports up to ~3 hours of video, and reportedly tops o3 and Claude 4 on Aider Polyglot, HLE, GPQA, SimpleQA, and FACTS Grounding. Safety sections cover automated red-teaming, reduced indirect prompt-injection success and memorization rates, and Frontier Safety Framework results: 2.5 Pro does not reach Critical Capability Levels (CCL) in CBRN, cyber, ML R&D, or deceptive alignment, though Cyber Uplift 1 triggered an early-warning threshold; a Gemini Plays Pokémon agent case (cleared in 406.5 hours on its second autonomous run) is also included.

## Practical use

Useful for understanding capability and cost differences across Gemini 2.X variants, measured effects of Thinking and thinking budgets, long-context and video benchmarks, and the methodology and results of frontier dangerous-capability (CCL) evaluations; suited to model selection and evaluation methodology reference.

## Evidence and limitations

The report is published by Google, with performance figures largely self-reported; competitor scores are mostly vendor-reported, and SWE-bench Verified results used different scaffolds across labs, so they are not directly comparable. MRCR-V2 scores drop notably at 1M context vs 128k; the Pokémon agent relied on extensive specialized scaffolding and the model cannot directly read screen pixels; external safety testing used the early Preview 05-06 version rather than the final GA release.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf)
