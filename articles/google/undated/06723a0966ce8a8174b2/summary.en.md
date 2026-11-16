---
article_id: 06723a0966ce8a8174b2
source_content_hash: 81176b27652b7bc6dce746de7d668bd9320efbce3e5ecaad5553ed2a9103f44f
source_summary_hash: 1cd0da12d39cda63652f4afc081ebace95440c2dee0290efee7a502a7a2edbf5
generated_at: '2026-11-16T15:52:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini 2.5 Pro was trained using Google's Tensor Processing Units (TPUs)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: c18cb2a71a2e2d372c3fd47fd9d6ced342bf7043d7642de2e994b74e89dfe155
---

# Gemini 2.5 Pro Model Card

The report covers Gemini 2.5 Pro (June 27, 2025 update, spanning the GA, Preview 05-06, and Experimental 03-25 versions): a natively multimodal sparse mixture-of-experts reasoning model supporting text, image, audio, and video input, with a 1M-token context window, 64K-token output, trained on TPUs with JAX and ML Pathways software. Knowledge cutoff is January 2025. Benchmarks show strong performance on reasoning, math, code, factuality, and long-context tasks, e.g., GPQA diamond 86.4%, AIME 2025 88.0%, MRCR v2 (8-needle) 128k average 58.0%, with comparisons against OpenAI o3, Claude 4, Grok 3, DeepSeek R1 and others. On safety, versus Gemini 1.5 Pro 002, the GA version shows slightly lower text and multilingual safety violations and slightly higher image-to-text violations, with large improvements in tone and instruction following (+18.4% and +14.8% respectively). Frontier Safety Framework (FSF) evaluations cover CBRN, cyber security, ML R&D, and deceptive alignment; no version reached any Critical Capability Level (CCL), but Cyber Uplift Level 1 hit an early-warning threshold, prompting increased testing frequency and mitigations. Known limitations include hallucination, limits in causal and counterfactual reasoning, and over-refusal.

## Practical use

Useful for understanding the model's input/output specs, training data and hardware, benchmark comparison methods against competitors (including pass@1 and single/multiple-attempt settings), and the FSF Critical Capability Level evaluation process and results, providing an official basis for model selection and safe deployment decisions.

## Evidence and limitations

Non-Gemini model scores are mostly vendor-reported with different scaffolding and infrastructure, so comparability is not guaranteed; MRCR v2 methodology changed from prior versions, and reliable scores could not be obtained for Claude Opus 4 and DeepSeek R1 on some benchmarks. The GA version's Deceptive Alignment evaluation is incomplete; safety evaluations are automated results with improved methodology not directly comparable to older model card numbers.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Pro-Model-Card.pdf)
