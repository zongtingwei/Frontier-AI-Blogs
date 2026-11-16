# Veo 3.1 Lite Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f30b285064f2a5f1fd7c4e6cb063d87e6a265c35f5b05712dd3df6eb739866f3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 8 April 2026

The report introduces Veo 3.1 Lite, a new addition to the Veo 3 series of video generation systems that synthesizes high-resolution videos with audio from text prompts or input images. It inherits its architecture, training data, data processing, and hardware/software details from the Veo 3 model card, and is distributed via API through Gemini API, Gemini AI Studio, Google Cloud / Vertex AI, Google Flow, and Google Workspace. In evaluations against Veo 3.1 Fast, it achieved a 54.6% overall win rate on text-to-video (T2V) across 1000 prompts and 47.2% on image-to-video (I2V) across 646 prompts; the report states safety evaluations found no safety regression relative to Veo 3.1, with intended use, limitations, and usage policies deferring to the Veo 3 model card.

## Practical use

Developers can quickly learn Veo 3.1 Lite's input/output forms, distribution channels, and win-rate comparisons against Veo 3.1 Fast to decide whether to adopt the API for high-resolution video generation with audio; architecture, data, and limitations require consulting the Veo 3 model card.

## Evidence and limitations

Architecture, training data, and known limitations are deferred to the Veo 3 model card without independent detail; evaluation results are only win rates versus Veo 3.1 Fast without methodology, raters, or dimensions, and are not absolute performance metrics; the safety conclusion is a developer-reported safety evaluation result.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-1-Lite-Model-Card.pdf)
