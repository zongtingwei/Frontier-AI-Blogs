# Gemini 4 Carbon Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/256cec7935d0eee237a49e03a28697724c9053383e2a86a23e3c39d44ea02c67.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 10 November 2026

This is Google DeepMind's November 2026 model card for Gemini 4 Carbon, a model built on Gemini 4 Argon and aimed at long-horizon agentic tasks in complex knowledge work, engineering, cybersecurity, and scientific reasoning. It supports text, image, audio, and video input with a combined input-plus-output context window of up to 1M tokens, text output, and configurable thinking levels to balance quality, latency, and cost. The card covers distribution channels (including Gemini App, Gemini API, Google AI Studio, Gemini for business, Google Antigravity, Google AI Mode, and the Fairwind Program for vetted cybersecurity defenders), evaluations through October 2026 across agentic coding, computer use, knowledge work, science and math, multimodal, long-context, and cybersecurity tasks, and safety results: internal automated safety evaluations versus Gemini 4 Argon showed +3.50 points text safety, +3.55 points multilingual safety, -1.00 points image-to-text safety, and 0.10-point changes each in tone and over-refusal; human red-teaming by experts independent of the development team found no severe issues with child safety meeting launch thresholds. Risk mitigation includes pretraining data filtering, post-training alignment, system-level filtering, and usage monitoring, plus strengthened Frontier Safety protections against CBRN and cybersecurity misuse.

## Practical use

Useful for understanding the model's capability positioning, distribution channels, context window specs, intended use cases (e.g., multi-step coding and debugging, scientific research, cybersecurity defense), and known limitations and safety evaluation data, informing model selection and usage terms.

## Evidence and limitations

Architecture, training data, hardware, and software details defer to the Gemini 4 Argon model card, and no concrete benchmark score tables are included; safety results are automated evaluations rather than human or red-team scores and are not directly comparable to earlier model cards. Knowledge cutoff is March 2026, and the report notes known limitations such as hallucination, jailbreak resistance, and timeouts.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf)
