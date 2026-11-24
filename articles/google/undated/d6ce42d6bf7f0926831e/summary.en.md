---
article_id: d6ce42d6bf7f0926831e
source_content_hash: bfc7dc4b3c79155786631906d2bb0bdd41a8c658775f13e5cff27fd5d2be7487
source_summary_hash: 769a4ea37ed11a1fc869dea5c10c622f2d38e8c281aeb0a0261cb22b0680c4e0
generated_at: '2026-11-24T06:27:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'target four harm categories (sexually explicit, dangerous

  content, hate, and harassment). They are text-to-text, decoder-only large

  language models'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:07+00:00'
  input_hash: 3d4bcdc6e5bb460f0e7e0a36c1ce5662a435f5667092c25d847f7bed172bef15
---

# ShieldGemma 1 Model Card

ShieldGemma is a family of open-weight English text-to-text content moderation models built on Gemma 2, in 2B, 9B, and 27B sizes, covering four harm categories: sexually explicit content, dangerous content, hate speech, and harassment. Models take inputs assembled from a fixed pattern (preamble, text to classify, safety policy description, and epilogue), run in scoring mode, and output strings starting with 'Yes' or 'No' to decide whether user input or model output violates a given policy, with policy wording distinguishing Prompt-only (input filtering) and Prompt-Response (output filtering) use cases. Fine-tuned on synthetic internal data and public datasets using TPUv5e, JAX, and ML Pathways, the models are evaluated with Optimal F1 and AU-PRC against OpenAI Mod API, LlamaGuard1/2, WildGuard, and GPT-4 on internal SG datasets and external sets like OpenAI Mod and ToxicChat; the 27B model scores 0.830/0.883 on SG Prompt, and Google reports better performance than same-size open models.

## Practical use

Gives developers a basis for selecting a moderation model: pick among three sizes by scale and latency needs, reuse the report's prompt templates and safety policy wording to build input/output filtering, and compare alternatives (e.g., OpenAI Mod API, LlamaGuard) via the benchmark tables.

## Evidence and limitations

Evaluation results are self-reported by Google using a specific prompt pattern; moderation benchmarks are limited and training/evaluation data may not represent real-world scenarios. The models are highly sensitive to user-defined safety policy descriptions and may behave unpredictably when language ambiguity and nuance must be understood; they support English only and are subject to Google's prohibited use policy.

[Source](https://ai.google.dev/gemma/docs/shieldgemma/model_card)
