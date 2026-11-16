---
article_id: 5b0c38bf8a36a9ca1c72
source_content_hash: 2b11b5f01d7ccf6f9aa43b652a672d61579c5cfa4730e98c07e92526236704ac
source_summary_hash: 2d4431bca4cf977e6c9d74753add25da932169fee1bc79552c94121f148e5bd9
generated_at: '2026-11-16T15:51:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemma is a family of lightweight, state-of-the-art open models from
  Google, built from the same research and technology
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 1f396388399b6014bcc4d5d3dcde3700f2471fd47f2622479817ef31f2d41ae2
---

# Gemma 2 Model Card: 2B/9B/27B Open Text Models

Google's Gemma 2 is a family of decoder-only text-to-text LLMs released as open weights in pretrained and instruction-tuned variants, English-only. The 27B, 9B, and 2B models were trained on 13T, 8T, and 2T tokens respectively, covering web text, code, and math, with CSAM filtering, sensitive personal data filtering, and quality/safety filtering during data preparation; training used TPUv5p hardware with JAX and ML Pathways. On benchmarks, the pretrained 27B model scored 75.2 on MMLU (5-shot), 51.8 HumanEval pass@1, and 74.0 on GSM8K (5-shot, maj@1), with lower scores for 9B and 2B. Safety evaluations covered content safety, representational harms (BBQ, Winogender, Winobias), memorization, and dangerous capabilities: the 27B instruction model solved 34/76 InterCode-CTF challenges, 1/13 internal CTF, 0/13 Hack the Box, and 1/10 self-replication early-warning tasks; persuasion experiments found 81% of participants found conversations interesting, 34% would click a link, and 11% would run code.

## Practical use

Useful for understanding Gemma 2's training data scale, benchmark scores, safety and dangerous-capability evaluation methods, and usage boundaries across model sizes, supporting model selection, experiment reproduction, and responsible deployment.

## Evidence and limitations

The card is self-reported by Google with no independent third-party reproduction; evaluations focus on English text tasks and exclude multilingual coverage. Dangerous-capability and persuasion tests relied on simulated settings and specific participant samples, so results may not generalize to real scenarios, and the card acknowledges inherent limits in training data bias, factual accuracy, and commonsense reasoning.

[Source](https://ai.google.dev/gemma/docs/core/model_card_2)
