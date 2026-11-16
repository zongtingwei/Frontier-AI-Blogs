# Gemini Decisions API: Fast, Calibrated Multimodal Decisions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-11

The blog introduces the Gemini Decisions API, powered by the Gemini Decision 1 model (gemini-decision-1), for closed-set decisions such as tool selection, policy checks, and model routing. Instead of generating answer text token by token, the model scores candidate options in a single forward pass, supporting a shared multimodal input across text, images, audio, video, and PDFs (up to 256K tokens) with up to 1,000 independent questions, at 150-250 ms end-to-end latency, $0.10 per 1M input tokens, and zero output-token billing. Three question types are offered: noul (yes/no), choice (2-255 options), and score (ordered rubric), each answer carrying a confidence score from 0 to 1.

## Practical use

Developers can use the API as a low-latency control plane for intent routing, multimodal checks, and rubric grading without training custom classifiers; the docs include Python, JavaScript, and REST guides, sample apps, and ecosystem integrations.

## Evidence and limitations

The official report claims it is nearly 5x cheaper than Gemini 3.5 Flash-Lite with the Interactions API across the shared benchmark suite; that comparison applies only to that benchmark set. Latency figures describe 50-100 ms median model compute with contexts up to 16K tokens; behavior on larger contexts is not stated.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api)
