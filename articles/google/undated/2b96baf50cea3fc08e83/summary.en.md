---
article_id: 2b96baf50cea3fc08e83
source_content_hash: 32f774af0dbdb89bc40e9a45e7e911387b296ba15a37c398a37cd3de20a55db6
source_summary_hash: 7226dd2c0266a861290c9a4d4630d9bcc16aed3e640718d0d560394b0a65755e
generated_at: '2026-11-16T15:52:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemma is a family of lightweight, state-of-the-art open models from
  Google, built from the same
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: e9dfba0407618652a866e89afb6bb136a7ff70a6a9117245ae2ba1870decc363
---

# Gemma 1 Model Card

This report describes Google's Gemma 1 family: decoder-only text-to-text LLMs built with the same research technology as Gemini, released with open weights in pretrained (PT) and instruction-tuned (IT) variants at 2B and 7B scales, generating English text. Training used roughly 6 trillion tokens (web documents, code, math) with CSAM and sensitive-data filtering, on TPUv5e hardware using JAX and ML Pathways. The pretrained 7B model scored 64.3 on MMLU (5-shot), 46.4 on GSM8K, and 32.3 on HumanEval pass@1 (average 56.4; the 2B averaged 44.9); safety evaluations covered content safety, representational harms, memorization, and CBRN risks with benchmarks like BBQ, BOLD, RealToxicity, and TruthfulQA, reported as meeting internal policy thresholds. IT versions had 1.0 and 1.1 updates; the report also covers limitations in factual accuracy, commonsense reasoning, and linguistic ambiguity, plus intended use and prohibited-use policies.

## Practical use

Provides official technical grounding for using or deploying Gemma open-weight models: training data composition, cleaning methods, quantitative benchmark scores, and safety results for scale selection and use-case decisions; the limitations and ethics sections serve as reference for responsible deployment and content-safety design.

## Evidence and limitations

Figures are officially self-reported, based on specific evaluation settings (e.g., 5-shot, 0-shot) that may differ under other settings; outputs are English-only and may be factually wrong or outdated. Passing internal policy thresholds does not mean no real-world risk; specific dataset sources are undisclosed, and the report reflects the state at release, not necessarily later versions.

[Source](https://ai.google.dev/gemma/docs/core/model_card)
