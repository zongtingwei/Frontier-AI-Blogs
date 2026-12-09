# ShieldGemma 1 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/7d491a310c0e344dd059c9b1e2caa16717c3f39753d0a722cf0a09757d51c279.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

ShieldGemma is a family of open-weight English text-to-text content moderation models built on Gemma 2, in 2B, 9B, and 27B sizes, covering four harm categories: sexually explicit content, dangerous content, hate speech, and harassment. Models take inputs assembled from a fixed pattern (preamble, text to classify, safety policy description, and epilogue), run in scoring mode, and output strings starting with 'Yes' or 'No' to decide whether user input or model output violates a given policy, with policy wording distinguishing Prompt-only (input filtering) and Prompt-Response (output filtering) use cases. Fine-tuned on synthetic internal data and public datasets using TPUv5e, JAX, and ML Pathways, the models are evaluated with Optimal F1 and AU-PRC against OpenAI Mod API, LlamaGuard1/2, WildGuard, and GPT-4 on internal SG datasets and external sets like OpenAI Mod and ToxicChat; the 27B model scores 0.830/0.883 on SG Prompt, and Google reports better performance than same-size open models.

## Practical use

Gives developers a basis for selecting a moderation model: pick among three sizes by scale and latency needs, reuse the report's prompt templates and safety policy wording to build input/output filtering, and compare alternatives (e.g., OpenAI Mod API, LlamaGuard) via the benchmark tables.

## Evidence and limitations

Evaluation results are self-reported by Google using a specific prompt pattern; moderation benchmarks are limited and training/evaluation data may not represent real-world scenarios. The models are highly sensitive to user-defined safety policy descriptions and may behave unpredictably when language ambiguity and nuance must be understood; they support English only and are subject to Google's prohibited use policy.

[Source](https://ai.google.dev/gemma/docs/shieldgemma/model_card)
