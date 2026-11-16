# Gemini 3.1 Flash-Lite Image Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f03d4a695a24c480f5ace904589072919f65f4d23cca91c666811c1dcc984f80.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 30 June 2026

The report describes Gemini 3.1 Flash-Lite Image, a natively multimodal model based on Gemini 3.1 Flash-Lite that accepts text, image, audio, and video input (1M token context window) and outputs images (4K tokens) and text (64K tokens), trained on Google TPUs with JAX and ML Pathways. Evaluation used capability and regression sets covering text-to-image (general T2I, multilingual text rendering, visual design) and editing tasks (general editing, stylization, character/object editing, sketch editing, multi-image and multi-turn), with SxS human Elo/win-rate judgments and one-sided AutoRater scoring. Key results: Thinking-version Elo of 1059.0±7.0 on general T2I and 983.0±9.0 on general editing—below Gemini 3.1 Flash Image (Nano Banana 2, 1062.0±8.0 general editing) and GPT 2 Response API (1122.0±12.0), above Gemini 2.5 Flash Image. Known limitations include blurry small-font text rendering, imperfect character consistency, weak instruction-following in sketch editing, occasional spatial confusion, and a January 2025 knowledge cutoff; safety work included red teaming and independent trust assessment, with frontier safety evaluation by Gemini 3.1 Pro judging it unlikely to reach Critical Capability Levels.

## Practical use

Useful for understanding the model's official evaluation methodology and Elo levels on image generation and editing, and as a selection benchmark (compared in the same tables with Nano Banana 2, GPT 2 Response API, Flux 2 Pro, etc.). The known-limitations list helps users avoid weak areas like small-text rendering and character consistency before deployment.

## Evidence and limitations

Results are Google's self-reported SxS human Elo and AutoRater scores reflecting relative preference on specific eval sets, not real-world performance. Training data and architecture details refer to the Gemini 3.1 Flash-Lite model card and are not separately disclosed here; the frontier safety conclusion was extrapolated via Gemini 3.1 Pro evaluation rather than direct testing of this model.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Flash-Lite-Image-Model-Card.pdf)
