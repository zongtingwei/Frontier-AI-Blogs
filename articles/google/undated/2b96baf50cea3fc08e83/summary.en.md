---
article_id: 2b96baf50cea3fc08e83
source_content_hash: 91546b549011c193df15d699927c6174ea45be4c5ffe9e30efb0fb214b8fe0ce
source_summary_hash: b886256e103154d30233b9f5b2b46d6730b5efb2cc469814de89c571254279e1
generated_at: '2026-11-24T06:27:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: totaling 6 trillion tokens. Here are the key components
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:07+00:00'
  input_hash: ae5e9cb8c1875d7eefcc26b3e0c643b1b0e479a1eeafe35ce2a48a41d7fec9f9
---

# Gemma 1 Model Card: Technical Report for 2B and 7B Open-Weight Text Models

This report introduces Google's Gemma 1 series: lightweight, text-to-text, decoder-only LLMs built on Gemini-family technology, released as open-weight pretrained (PT) and instruction-tuned (IT) variants for tasks like QA, summarization, and reasoning. Training used ~6 trillion tokens, mainly English web text, code, and math, filtered for CSAM, sensitive personal information, quality, and safety, on TPUv5e hardware with JAX and ML Pathways under a single-controller setup. Benchmark results include MMLU (5-shot) of 42.3 and 64.3 for the 2B and 7B PT models, GSM8K (maj@1) of 17.7 and 46.4, HumanEval pass@1 of 22.0 and 32.3, and average scores of 44.9 and 56.4; safety evaluations covered content safety, representational harms (BBQ, Winogender, Winobias), memorization, and large-scale risks such as CBRN, with Gemma 1.0 and 1.1 IT figures on RealToxicity, TruthfulQA, and BBQ also reported.

## Practical use

Useful as a reference for Gemma 1's per-size training data composition, data cleaning, hardware and software stack, and specific capability and safety benchmark numbers when comparing or selecting models.

## Evidence and limitations

The report contains official self-reported results as of its writing, not the models' current state; benchmark values depend on specific shot settings and datasets and do not equal real-world performance. Safety evaluation details (human assessment and internal red-teaming) are incomplete despite claimed compliance with internal policy thresholds; training data is mostly English with multilingual capability not detailed, and the report acknowledges possible factual errors, outdated content, and weaknesses in open-ended complex tasks and commonsense reasoning.

[Source](https://ai.google.dev/gemma/docs/core/model_card)
