# Gemini 2.5 Technical Report: Architecture, Evaluation, and Safety Analysis of the Gemini 2.X Model Family

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d10cf3e99841b6411901de4a1fb8538a3cd9aab3cc84880941811d8dd7e86a1a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces the Gemini 2.X family (2.5 Pro, 2.5 Flash, 2.0 Flash, 2.0 Flash-Lite): sparse MoE Transformers with native text, image, audio, and video input, 1M+ token context, and native tool use. The 2.5 series adds Thinking (reasoning at inference time with a configurable budget) via reinforcement learning, and smaller models use distillation training; the family is claimed to be the first trained on TPUv5p, with slice-level elastic fault tolerance and SDC detection. Gemini 2.5 Pro scores 88.0% on AIME 2025 (vs 17.5% for 1.5 Pro), 86.4% on GPQA (diamond), 74.2% on LiveCodeBench, 82.2% on Aider Polyglot, and 67.2% on SWE-bench Verified (multiple attempts), supports up to ~3 hours of video, and reportedly tops o3 and Claude 4 on Aider Polyglot, HLE, GPQA, SimpleQA, and FACTS Grounding. Safety sections cover automated red-teaming, reduced indirect prompt-injection success and memorization rates, and Frontier Safety Framework results: 2.5 Pro does not reach Critical Capability Levels (CCL) in CBRN, cyber, ML R&D, or deceptive alignment, though Cyber Uplift 1 triggered an early-warning threshold; a Gemini Plays Pokémon agent case (cleared in 406.5 hours on its second autonomous run) is also included.

## Practical use

Useful for understanding capability and cost differences across Gemini 2.X variants, measured effects of Thinking and thinking budgets, long-context and video benchmarks, and the methodology and results of frontier dangerous-capability (CCL) evaluations; suited to model selection and evaluation methodology reference.

## Evidence and limitations

The report is published by Google, with performance figures largely self-reported; competitor scores are mostly vendor-reported, and SWE-bench Verified results used different scaffolds across labs, so they are not directly comparable. MRCR-V2 scores drop notably at 1M context vs 128k; the Pokémon agent relied on extensive specialized scaffolding and the model cannot directly read screen pixels; external safety testing used the early Preview 05-06 version rather than the final GA release.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf)
