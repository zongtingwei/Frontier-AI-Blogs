# CodeGemma Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/9c08278b6d57ebd22c870e06c23293f803b7953557a5e9bf66cdf3e0df3fb2f4.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

CodeGemma is a family of lightweight open code models built on Gemma, decoder-only text-to-text or text-to-code models with three variants: a 7B pretrained model for code completion and generation, a 7B instruction-tuned model for code chat and instruction following, and a 2B pretrained model for fast code completion. The pretrained variants were further trained on 500 to 1000 billion tokens, mostly from open math datasets and synthetic code, using FIM training (80-90% rate, PSM/SPM split evenly), repository-level packing based on dependency graphs and unit tests, and syntax-aware prefix/suffix splitting; training used TPUv5e, JAX, and ML Pathways. Benchmarks: 7B-IT scores 56.1 on HumanEval (60.4 for 1.1) and 54.2 on MBPP (55.6 for 1.1); 2B scores 78.4 on single-line and 51.4 on multi-line HumanEval completion; BabelCode covers C++, C#, Go, Java, JavaScript, Kotlin, Python, and Rust, with claims of better performance than same-size open models. Safety evaluation included structured testing and red-teaming covering content safety, representational harms, and autonomous cyber-attack capability, meeting internal policy thresholds.

## Practical use

Readers can learn each variant's intended use (completion, generation, chat, teaching), the training data methods (FIM, repository-level packing), and exact benchmark scores, helping developers pick a variant by scenario and replicate or compare evaluations of similar open code models.

## Evidence and limitations

Benchmark scores were self-evaluated by Google using standard test sets like HumanEval and MBPP and do not directly reflect real engineering performance; natural-language ability for the 7B model is shown only in bar charts without numeric values. Safety assessment relied on the vendor's internal red-teaming and policy thresholds, with details inherited from the Gemma model card; the report omits full risk mitigation and failure case data.

[Source](https://ai.google.dev/gemma/docs/codegemma/model_card)
