# Introducing Agentic Video Understanding with Gemini

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-01

The blog announces agentic video understanding across Gemini 3.7 Flash, 3.6 Flash, and 3.5 Flash-Lite: instead of processing video at a fixed frame rate, the model uses internal tools to dynamically search, scan, and inspect target segments. Official benchmarks show analysis costs reduced by up to 66%, token consumption by up to 88%, and accuracy improved by up to 7%, with the largest gains on long-form video. The feature is available in Google AI Studio and the Gemini Enterprise Agent Platform at standard token pricing with no additional feature fee.

## Practical use

Developers can set processing to agentic in the API configuration for sub-second moment retrieval, long-form needle-in-a-haystack search, anomaly detection, and counting, significantly cutting long-video analysis costs.

## Evidence and limitations

Cost, token, and accuracy figures come from Google's evaluations on standard video benchmarks, i.e., vendor-reported results; real-world partner quotes are presented as images whose details cannot be verified from the text.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-agentic-video-in-gemini)
