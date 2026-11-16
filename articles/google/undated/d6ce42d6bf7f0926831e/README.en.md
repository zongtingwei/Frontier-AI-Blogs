# ShieldGemma 1 Model Card: Gemma 2-Based Safety Content Moderation Models

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/7bb33027e2fd0de2fcad66adf86c18b61e3aca83ca119c346e889af68acea84d.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

ShieldGemma 1 is a series of safety content moderation models built on Gemma 2, covering four harm categories: sexually explicit content, dangerous content, hate speech, and harassment. These decoder-only text-to-text LLMs come in 2B, 9B, and 27B sizes with English-only open weights; inputs concatenate a preamble (using LLM-as-a-judge to frame the model as a policy expert), the user prompt and optional model response wrapped in <start_of_turn>/<end_of_turn>, a safety policy description, and a closing instruction, with outputs starting with "Yes" or "No" indicating whether content violates the given policy. Trained on TPUv5e with JAX and ML Pathways, the base model inherits Gemma 2 training data and is fine-tuned on synthetic internal data and public datasets; evaluation on internal SG data and external benchmarks like OpenAI Mod and ToxicChat using Optimal F1 and AU-PRC shows the 27B model achieving F1 of 0.830 on SG Prompt and 0.758 on SG Response, and 9B reaching 0.821 F1 on OpenAI Mod, with compared baselines (OpenAI Mod API, LlamaGuard1/2, WildGuard, GPT-4) scoring lower on most benchmarks.

## Practical use

Useful for understanding ShieldGemma 1's prompt format, policy statement templates for the four harm categories, and benchmark figures across model sizes, providing a reference for building or comparing LLM content moderation solutions; the tables allow direct comparison with OpenAI Mod API, LlamaGuard, WildGuard, and GPT-4.

## Evidence and limitations

The report contains Google's self-reported results, covers English only, and the synthetic internal training data is not detailed; it acknowledges limited benchmarks for moderation evaluation and that training/evaluation data may not represent real-world scenarios. The model is highly sensitive to user-defined policy phrasing and may behave unpredictably on tasks requiring understanding of linguistic ambiguity and nuance; some competing baselines lack AU-PRC scores, and fairness assessment details are not expanded on this page.

[Source](https://ai.google.dev/gemma/docs/shieldgemma/model_card)
