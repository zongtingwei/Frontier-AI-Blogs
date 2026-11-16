# Nano Banana 2.1 Model Card: Gemini 3 Series Image Generation and Editing Model

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/397b41ff808a7d2aa2d601afeb2b84c3c0574239281eb1d619996eed7d880566.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 6 October 2026

The report introduces Nano Banana 2.1, an image generation and editing model in the Gemini 3 series built on Gemini 3.6 Flash. It supports text and image input (context window up to 1M tokens) and outputs images (4K tokens) and text (64K tokens), distributed via the Gemini App, Google AI Studio, the Gemini API, Google Search AI Mode, Google Ads, Google Flow, and Google Stitch. Evaluations cover text-to-image, editing (including character/product consistency, inpainting, and multi-image editing), and multi-turn conversations, using SxS human comparisons for Elo scores and one-sided AutoRater for factuality; October 2026 results show a Thinking-version overall preference Elo of 1050±14, generally higher editing benchmark scores than comparison models, and an infographic factuality score of 0.521. The report lists known limitations and states that human red-teaming and frontier safety evaluations found the model does not reach any Tracked or Critical Capability Levels (T/CCL).

## Practical use

Useful for understanding the model's architectural origin, input/output specs, distribution channels, benchmark methods and scores, and the officially listed limitations (text rendering, character consistency, spatial orientation) and knowledge cutoff (March 2026 for Gemini 3.6 Flash, January 2025 for some domains), aiding model selection and risk assessment.

## Evidence and limitations

The Elo scores and AutoRater factuality results are vendor-reported evaluations with confidence intervals but no third-party verification; training data, architecture, and safety details are deferred to other model cards such as Gemini 3.6 Flash and Gemini 3.1 Pro, and the frontier safety conclusion is inferred from related models rather than a direct assessment of Nano Banana 2.1. The report was released in October 2026 and reflects that point in time.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Nano-Banana-2-1-Model-Card.pdf)
