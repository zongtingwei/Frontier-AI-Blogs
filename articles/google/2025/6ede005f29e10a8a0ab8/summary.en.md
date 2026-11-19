---
article_id: 6ede005f29e10a8a0ab8
source_content_hash: a6cad45fe149911bdd1bc2260e3e6971a3d9fbd05f1787497ab7ce5f29c955e4
source_summary_hash: 94576131b0f36701170adf40d629404be4ff3cac1d0a543fc6fb6cf92e02db3a
generated_at: '2026-11-19T05:51:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'turn a model’s thinking

  on or off'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:52:20+00:00'
  input_hash: a8547847f6fdbc516ff689a3d35654df07d9b7974d4bcd8fe798797d86aa50b0
---

# Gemini 2.5 Flash Preview Model Card (updated June 6, 2025): Hybrid Reasoning and Evaluation Results

The report covers Gemini 2.5 Flash Preview (the 04-17 and 05-20 versions), Google's first fully hybrid reasoning model, where developers can toggle thinking and set a thinking budget to trade off quality, cost, and latency. Built on the sparse MoE Transformer architecture from Gemini 2.0/1.5, it accepts text, image, audio, and video input, with a 1M-token context window, 64K-token output, and training on TPUs, JAX, and ML Pathways. May 2025 evaluation results (mostly pass@1) include GPQA diamond 82.8%, AIME 2025 72.0%, LiveCodeBench v5 63.9%, SWE-Bench Verified 60.4%, MMMU 79.7%, MRCR v2 128k 74% (1M pointwise 32%), and FACTS Grounding 85.3%. Safety evaluations are reported as percentage changes relative to Gemini 2.0 Flash: text-to-text safety +8.7% (non-severe violations; the original labels this an improvement despite positive sign convention indicating increased violation rates), instruction following +33.5%, and tone +12.7%, with human review confirming most changes were false positives or non-severe. The model underwent human and automated red-teaming, assurance evaluations, and Frontier Safety Framework testing; Flash itself was not separately tested but inferred unlikely to reach critical capability levels based on evaluations of the more capable 2.5 Pro.

## Practical use

Provides developers using Gemini 2.5 Flash Preview with the model's capability boundaries, an explanation of hybrid reasoning and the thinking budget mechanism, cross-model benchmark comparisons (including OpenAI o4-mini, Claude 3.7 Sonnet, Grok 3, and DeepSeek R1), and a reference for safety governance processes, useful for model selection and risk assessment.

## Evidence and limitations

Scores are as of May 2025 and not directly comparable to earlier model cards due to benchmark updates; non-Gemini model scores are mostly vendor-reported, and SWE-bench Verified used different scaffolding, limiting cross-model comparability. The model has limitations in hallucination, causal understanding, and complex logical reasoning, thinking budget compliance may be inconsistent, the knowledge cutoff is January 2025, and this is a Preview model card rather than a post-launch technical report.

[Source](https://web.archive.org/web/20250614173040id_/https://storage.googleapis.com/model-cards/documents/gemini-2.5-flash-preview.pdf)
