# Gemini 2.5 Pro Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/247f1ba6fc665333ade40fa8871b668e6f652e285c9561de2c57194183e6cf53.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 27 June 2025

The report covers Gemini 2.5 Pro (June 27, 2025 update, spanning the GA, Preview 05-06, and Experimental 03-25 versions): a natively multimodal sparse mixture-of-experts reasoning model supporting text, image, audio, and video input, with a 1M-token context window, 64K-token output, trained on TPUs with JAX and ML Pathways software. Knowledge cutoff is January 2025. Benchmarks show strong performance on reasoning, math, code, factuality, and long-context tasks, e.g., GPQA diamond 86.4%, AIME 2025 88.0%, MRCR v2 (8-needle) 128k average 58.0%, with comparisons against OpenAI o3, Claude 4, Grok 3, DeepSeek R1 and others. On safety, versus Gemini 1.5 Pro 002, the GA version shows slightly lower text and multilingual safety violations and slightly higher image-to-text violations, with large improvements in tone and instruction following (+18.4% and +14.8% respectively). Frontier Safety Framework (FSF) evaluations cover CBRN, cyber security, ML R&D, and deceptive alignment; no version reached any Critical Capability Level (CCL), but Cyber Uplift Level 1 hit an early-warning threshold, prompting increased testing frequency and mitigations. Known limitations include hallucination, limits in causal and counterfactual reasoning, and over-refusal.

## Practical use

Useful for understanding the model's input/output specs, training data and hardware, benchmark comparison methods against competitors (including pass@1 and single/multiple-attempt settings), and the FSF Critical Capability Level evaluation process and results, providing an official basis for model selection and safe deployment decisions.

## Evidence and limitations

Non-Gemini model scores are mostly vendor-reported with different scaffolding and infrastructure, so comparability is not guaranteed; MRCR v2 methodology changed from prior versions, and reliable scores could not be obtained for Claude Opus 4 and DeepSeek R1 on some benchmarks. The GA version's Deceptive Alignment evaluation is incomplete; safety evaluations are automated results with improved methodology not directly comparable to older model card numbers.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Pro-Model-Card.pdf)
