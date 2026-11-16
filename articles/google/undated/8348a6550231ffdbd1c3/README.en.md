# Gemini 2.5 Flash and Gemini 2.5 Flash Image Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f3221d9458b2fed961c4eb8bef0b33a8164550a7e87b3805278209d12e9f34af.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 26 September 2025

This report introduces Gemini 2.5 Flash and its native image (Gemini 2.5 Flash Image) and audio (Gemini 2.5 Flash Audio) capabilities. Gemini 2.5 Flash is Google's first fully hybrid reasoning model; developers can toggle thinking mode on or off and set a thinking budget to trade off quality, cost, and latency. The architecture is a sparse mixture-of-experts (MoE) Transformer supporting text, image, audio, and video input, with a 1M-token context window and 64K text output, plus 32K output each for image and audio. Pretraining data covers public web, code, images, audio, and video; post-training uses reviewed instruction fine-tuning, human preference, and tool-use data; training ran on TPUs with JAX and ML Pathways. The September 2025 preview scored 80.8% on GPQA diamond (single attempt), 75.6% on AIME 2025, 71.7% on LiveCodeBench v5, and 54.0% on SWE-Bench Verified; non-Gemini model scores are vendor-reported with differing scaffolding and setups. Gemini 2.5 Flash Image ranked first on LMArena's text-to-image and image editing leaderboards as of August 25, 2025, with preference and editing scores compared against Imagen 4 Ultra, GPT Image 1, and others. Safety coverage includes training-time and deployment-time evaluations, human and automated red teaming, and assurance assessments; automated instruction-following evaluations improved roughly 28%-30% over Gemini 2.0 Flash, with occasional preachy tone as the main safety limitation. Knowledge cutoff is January 2025.

## Practical use

Useful as the official reference for the Gemini 2.5 Flash family's input/output specifications, architecture and training overview, benchmark scores, and comparison methodology; developers can use it to judge fit for scenarios needing low-cost thinking, broad capabilities, and agentic tool calling, and to see official evaluation results and known limitations for image generation/editing and voice-agent capabilities.

## Evidence and limitations

Text evaluations cover only Gemini 2.5 Flash; non-Gemini results are vendor-reported with inconsistent scaffolding and inference settings, so comparisons are not fully equivalent. Evaluation procedures were updated from previous model cards (e.g., 8-needle MRCR v2 and SimpleQA Verified), so scores are not directly comparable across model cards; this is the December 2025 version reflecting the state at that time.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Model-Card.pdf)
