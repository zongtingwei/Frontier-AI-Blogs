---
article_id: 1b21f588257769536364
source_content_hash: 19d58fce4fc92262f938a326a34c02219e2c64a343e9dc6d33928abebf737993
source_summary_hash: 1a687dbae7628456d5f61b1c2357add2ca2e50c00cfdbb053bfae6f82957eecd
generated_at: '2026-11-24T06:27:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: checks the safety of both synthetic and natural images against key
  categories to
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:10+00:00'
  input_hash: 9970fc2e61c266ecce17f5997daefa802ce4763feed81c73bc70f558c4ff91bd
---

# ShieldGemma 2 Model Card

ShieldGemma 2 is a 4-billion-parameter image safety classifier built on the Gemma 3 4B IT checkpoint, checking synthetic or natural images against safety policies. It takes an image plus a policy-defined prompt instruction and outputs Yes/No token probabilities in scoring mode, with a higher Yes score indicating more likely policy violation. It covers three harm categories—sexually explicit content, dangerous content, and violence/gore—English only, trained on a safety-relevant subset of WebLI natural images plus synthetically generated images (with CSAM filtering), using TPUv5e, JAX, and ML Pathways. On internal benchmarks (~500 examples per category, positive rates 39% explicit, 67% dangerous, 32% violence), ShieldGemma-2-Image-4B reported scores of 87.6/89.7/88.6, 95.6/91.9/93.7, and 80.3/90.4/85.0 across the three categories, above LlavaGuard 7B, GPT-4o mini, and Gemma-3-4B-IT in the comparison table.

## Practical use

Developers building image generation or multimodal applications can use it to filter input or output images across the three policy categories, with Yes/No probabilities enabling classification metrics and calibration; the model card also provides safety policy guideline text for custom prompts.

## Evidence and limitations

The report notes limited benchmarks for content moderation evaluation and that training/evaluation data may not represent real scenarios; the model is highly sensitive to user-provided safety principle wording and may behave unpredictably where linguistic ambiguity and nuance matter. Internal benchmarks are self-built synthetic data (external benchmark results appear in a separate technical report), and the internal benchmark table does not specify the metric type; the model is subject to Google's Prohibited Use Policy.

[Source](https://ai.google.dev/gemma/docs/shieldgemma/model_card_2)
