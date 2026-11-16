# Gemini 3.5 Flash-Lite Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d4d8e79d69377a5d1add81b7833197f3e84dd6ebe983b5d5a39f1530e2052571.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 21 July 2026

The model card introduces Gemini 3.5 Flash-Lite, a natively multimodal reasoning model in the Gemini 3 series built on Gemini 3.1 Flash-Lite, positioned for low cost and low latency in translation, classification, high-throughput tasks, and agentic workflows. It accepts text, image, audio, and video input with a context window up to 1M tokens and 64K output, was released in July 2026, and is distributed via the Gemini App, Google AI Studio, Gemini Enterprise Agent Platform, and Gemini API. The card reports internal automated safety evaluations versus Gemini 3.1 Flash-Lite (text safety 8.14% lower, multilingual safety 0.92% lower, image-to-text safety 0%, tone improved 3.04%, unnecessary refusals up 5.32%), human red-teaming by experts independent of the development team with child safety meeting release thresholds, and a Frontier Safety assessment inferring from Gemini 3.1 Pro results that the model is unlikely to reach any Critical Capability Levels; known limitations include hallucination, knowledge cutoff (March 2026 in some domains, January 2025 in others), occasional delays or timeouts, and ongoing jailbreak-resistance improvements.

## Practical use

Useful for checking the officially reported specifications, intended use cases (high-throughput document processing, video reasoning, coding, agentic workflows), safety evaluation data, and knowledge cutoff before selecting or deploying the model.

## Evidence and limitations

Architecture, training data, hardware/software, and detailed benchmark results are deferred to Gemini 3.1 Flash-Lite or external sites; safety results are automated evaluations, not human assessment, and the card notes new methods are not directly comparable to prior model card results. The Frontier Safety conclusion is an inference from Gemini 3.1 Pro rather than direct evaluation of this model, and content reflects the July 2026 release state, so product availability may have changed.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-5-Flash-Lite-Model-Card.pdf)
