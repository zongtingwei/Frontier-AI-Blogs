---
article_id: eb36e05ed6a1a63bd854
source_content_hash: d3e2a319ca32dae1f12c7f0e64a16424d960a2bfc954654c69bf181e5aea9ccb
source_summary_hash: 33d0e68fcc6a915b2fdb4eb3c63dda298fec62372435ec5d84f7da24b0d1771f
generated_at: '2026-11-16T15:51:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: CodeGemma 2B and 7B pretrained variants are further trained on an additional
  500 to 1000 billion tokens
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:36+00:00'
  input_hash: 55b99a483d2e3d052d64d13f02ed50f6a73fea0dea21a17e37d290b356447bb8
---

# CodeGemma Model Card

CodeGemma is a family of lightweight open code models built on Gemma, decoder-only text-to-text or text-to-code models with three variants: a 7B pretrained model for code completion and generation, a 7B instruction-tuned model for code chat and instruction following, and a 2B pretrained model for fast code completion. The pretrained variants were further trained on 500 to 1000 billion tokens, mostly from open math datasets and synthetic code, using FIM training (80-90% rate, PSM/SPM split evenly), repository-level packing based on dependency graphs and unit tests, and syntax-aware prefix/suffix splitting; training used TPUv5e, JAX, and ML Pathways. Benchmarks: 7B-IT scores 56.1 on HumanEval (60.4 for 1.1) and 54.2 on MBPP (55.6 for 1.1); 2B scores 78.4 on single-line and 51.4 on multi-line HumanEval completion; BabelCode covers C++, C#, Go, Java, JavaScript, Kotlin, Python, and Rust, with claims of better performance than same-size open models. Safety evaluation included structured testing and red-teaming covering content safety, representational harms, and autonomous cyber-attack capability, meeting internal policy thresholds.

## Practical use

Readers can learn each variant's intended use (completion, generation, chat, teaching), the training data methods (FIM, repository-level packing), and exact benchmark scores, helping developers pick a variant by scenario and replicate or compare evaluations of similar open code models.

## Evidence and limitations

Benchmark scores were self-evaluated by Google using standard test sets like HumanEval and MBPP and do not directly reflect real engineering performance; natural-language ability for the 7B model is shown only in bar charts without numeric values. Safety assessment relied on the vendor's internal red-teaming and policy thresholds, with details inherited from the Gemma model card; the report omits full risk mitigation and failure case data.

[Source](https://ai.google.dev/gemma/docs/codegemma/model_card)
