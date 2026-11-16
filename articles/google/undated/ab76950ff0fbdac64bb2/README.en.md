# Gemini 2.5 Flash-Lite Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/3fd8835ea1b38974d88fab496b89f1d0587e4955ab030b0c844f17652c893a7b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 26 September 2025

This is the official model card for Gemini 2.5 Flash-Lite (released September 26, 2025), a hybrid-reasoning model with switchable thinking, sparse MoE architecture, and native multimodal support (text, image, audio, video input), with a 1M-token context window and 64K-token output. It targets high-throughput, low-latency, cost-sensitive tasks such as translation and classification, was trained on TPUs with JAX and ML Pathways using deduplicated, safety- and quality-filtered web, code, image, audio, and video data, and outperforms 2.0 Flash-Lite broadly (e.g., SWE-Bench Verified 31.6% single-attempt / 27.6% thinking mode, GPQA diamond 64.6%–71.7%, LiveCodeBench v5 up to 58.4%). The Preview (09-2025) version released September 25, 2025 improves instruction following, conciseness, multimodality, and translation; safety testing included manual and automated red teaming, with a preachy tone as the main safety limitation.

## Practical use

Helps developers quickly understand the model's capability boundaries, benchmark scores, and suitable use cases for selection in high-concurrency, low-latency applications; safety evaluation results and known limitations inform risk assessment and deployment decisions.

## Evidence and limitations

Benchmark scores depend on specific settings (e.g., pass@1, AI Studio API default sampling); Aider results are not directly comparable to the official leaderboard due to setup differences, some benchmarks come from third-party leaderboards, and evaluation procedures were updated so results are not directly comparable to older model cards. Frontier Safety assessments borrowed Gemini 2.5 Pro Preview results rather than directly evaluating Flash-Lite, some safety evaluations were automated rather than human or red-team based, and the knowledge cutoff is January 2025.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Lite-Model-Card.pdf)
