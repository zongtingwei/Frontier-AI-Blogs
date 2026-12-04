---
article_id: 2ea956b89775aa4a05c9
source_content_hash: d823d2293b0b86f8a6edbc9fdc17ea3a996863991af403ecf0258d80c88a0d6d
source_summary_hash: 2b5399697cdbe8b90cb0b34b1cf6065d2ace3d07f12afd582e1a5c2cc9aad9bc
generated_at: '2026-12-04T02:21:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Built on Gemma 4 and trained on an expanded body of clinical knowledge
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:22:48+00:00'
  input_hash: a7592dbda069a4e4efa91c9e88dd109c6447f377a1edc426d3ff8147a55d8d0d
---

# Introducing MedGemma 2: our most advanced open model for healthcare

Google has released MedGemma 2, an open-source healthcare model built on Gemma 4 and trained on an expanded body of clinical knowledge. It supports querying FHIR electronic health records, generating code for clinical score calculations, and retrieving and citing medical literature and institutional guidelines. Two versions are offered: a 26B MoE model (activating only 4B parameters at inference) and an E4B version for devices such as phones. Google says the MedGemma series has been downloaded over 10 million times with over 1,000 derivative models, citing use cases from Jacaranda Health in Tanzania and AIIMS in India.

## Practical use

Developers can learn about the model's tool-calling, record-access, and guideline-citation capabilities, choose between the 26B MoE or E4B version by deployment scenario, and obtain it via Hugging Face, Ollama, or LiteRT-LM.

## Evidence and limitations

The models require clinical supervision and local validation, and effectiveness depends on each institution's own adaptation. The application cases are institution self-reports; the post provides no clinical evaluations or efficacy data.

[Source](https://blog.google/innovation-and-ai/technology/health/medgemma-2)
