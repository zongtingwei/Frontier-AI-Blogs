---
article_id: 3527ea37c977778380de
source_content_hash: 7cdadb18fe0786ac555aaf05ee4d79586699b3fdfc369c4e4a1fdc4969a87154
source_summary_hash: a9725e3fa13d73adc24800d0a2e3a4052e492ba94f47162a3c700f1c795ef99e
generated_at: '2026-11-16T15:52:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini 2.0 Flash-Lite performs better than Gemini 1.5 Flash on the
  majority of benchmarks, at the same speed and cost
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: 1d2652041c33be935813720635170eb45c4cb45d493c1ce4534f7141d7e19487
---

# Gemini 2.0 Flash-Lite Model Card

Google's model card describes Gemini 2.0 Flash-Lite, positioned as the most cost-efficient model in the Gemini 2.0 series for low-cost workflows. It is a sparse Mixture-of-Experts Transformer accepting text, image, audio, and video input with a 1,048,576-token context window, 8,192-token output limit, and June 2024 knowledge cutoff, trained and served on sixth-generation Trillium TPUs with JAX and ML Pathways. Benchmarks show it outperforms Gemini 1.5 Flash on most benchmarks at the same speed and cost (e.g., MMLU-Pro 71.6% vs 67.3%, MATH 86.8%, MMMU 68.0%), though it trails 1.5 Flash on long-context MRCR (58.0% vs 71.9%) and LiveCodeBench v5 (28.9% vs 30.7%); safety evaluations mostly show lower violation rates than Gemini 1.5 Pro 002, with a small image-to-text regression, and the model has fewer features than Gemini 2.0 Flash.

## Practical use

Helps developers understand the model's positioning, input/output specs, and hardware, and use the cross-model benchmark tables (general, code, reasoning, math, multilingual, long context, image, audio, video) to judge its fit for low-cost, high-throughput applications; the safety results and known limitations support pre-deployment risk assessment.

## Evidence and limitations

Benchmark figures are Google's self-reported results, some marked Public Preview and subject to change; the model lacks some features of Gemini 2.0 Flash (e.g., multimodal API support), scores below Gemini 1.5 Flash on long-context MRCR and LiveCodeBench, has a June 2024 knowledge cutoff, and shares common base-model limits such as hallucination, over-refusal, and weaker causal understanding and complex logical reasoning.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Lite-Model-Card.pdf)
