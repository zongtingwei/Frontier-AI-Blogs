# Gemini 3.1 Pro Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/70bcda79a248255d2c858600cb1fecae9ea30278c942684754df0bca71ca8315.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 19 February 2026

The report introduces Gemini 3.1 Pro, officially described as the next-generation iteration of the Gemini 3 series, built on Gemini 3 Pro. It supports text, image, audio, and video input, a 1M-token context window, and 64K text output. Benchmarks covering reasoning, multimodality, agentic tool use, multilingual, and long-context tasks reportedly show significant improvement over Gemini 3 Pro. On safety, automated content safety, multilingual safety, tone, and over-refusal evaluations changed within ±0.33% versus Gemini 3.0 Pro, with human-reviewed declines mostly false positives or non-serious; child safety assessments met release thresholds. Under the Frontier Safety Framework (FSF), Deep Think mode was fully evaluated: CBRN, harmful manipulation, ML R&D, and alignment-faking domains did not reach Critical Capability Level (CCL) alert thresholds; the cyber domain received additional testing because Gemini 3 Pro had reached the threshold, and the new model improved and reached the alert threshold but not CCL, while Deep Think mode performed worse once inference cost was considered. The report notes automated safety evaluation results fluctuate and are not directly comparable to older model cards.

## Practical use

Provides the model's input/output specs, distribution channels (Gemini App, Vertex AI, AI Studio, Gemini API, etc.), intended use cases (agentic tasks, advanced coding, long-context and multimodal understanding, algorithm development), and FSF conclusions across five risk domains, useful for assessing capability limits and deployment risk.

## Evidence and limitations

This official model card (published February 2026) defers architecture, training data, and hardware details to the Gemini 3 Pro model card; benchmark and safety results are officially self-reported, with fluctuating automated safety results not directly comparable to older cards; FSF conclusions rest on specific Deep Think test settings.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Pro-Model-Card.pdf)
