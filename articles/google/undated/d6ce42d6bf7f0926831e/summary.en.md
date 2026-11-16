---
article_id: d6ce42d6bf7f0926831e
source_content_hash: bf01317719a2b273099eaf29dabe2fa3aba754790c997149e1ae1b7ab6f8a3b3
source_summary_hash: 8cdc32ed5fad31ca7acc0e6a3c435cf01a4bd931770414c6cca6684a39b86187
generated_at: '2026-11-16T15:51:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: ShieldGemma is a series of safety content moderation models built upon
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 8ecd54aff9181f3538728bad38c2bd8266e37c3fcac266648ffc9fc832fa96cb
---

# ShieldGemma 1 Model Card: Gemma 2-Based Safety Content Moderation Models

ShieldGemma 1 is a series of safety content moderation models built on Gemma 2, covering four harm categories: sexually explicit content, dangerous content, hate speech, and harassment. These decoder-only text-to-text LLMs come in 2B, 9B, and 27B sizes with English-only open weights; inputs concatenate a preamble (using LLM-as-a-judge to frame the model as a policy expert), the user prompt and optional model response wrapped in <start_of_turn>/<end_of_turn>, a safety policy description, and a closing instruction, with outputs starting with "Yes" or "No" indicating whether content violates the given policy. Trained on TPUv5e with JAX and ML Pathways, the base model inherits Gemma 2 training data and is fine-tuned on synthetic internal data and public datasets; evaluation on internal SG data and external benchmarks like OpenAI Mod and ToxicChat using Optimal F1 and AU-PRC shows the 27B model achieving F1 of 0.830 on SG Prompt and 0.758 on SG Response, and 9B reaching 0.821 F1 on OpenAI Mod, with compared baselines (OpenAI Mod API, LlamaGuard1/2, WildGuard, GPT-4) scoring lower on most benchmarks.

## Practical use

Useful for understanding ShieldGemma 1's prompt format, policy statement templates for the four harm categories, and benchmark figures across model sizes, providing a reference for building or comparing LLM content moderation solutions; the tables allow direct comparison with OpenAI Mod API, LlamaGuard, WildGuard, and GPT-4.

## Evidence and limitations

The report contains Google's self-reported results, covers English only, and the synthetic internal training data is not detailed; it acknowledges limited benchmarks for moderation evaluation and that training/evaluation data may not represent real-world scenarios. The model is highly sensitive to user-defined policy phrasing and may behave unpredictably on tasks requiring understanding of linguistic ambiguity and nuance; some competing baselines lack AU-PRC scores, and fairness assessment details are not expanded on this page.

[Source](https://ai.google.dev/gemma/docs/shieldgemma/model_card)
