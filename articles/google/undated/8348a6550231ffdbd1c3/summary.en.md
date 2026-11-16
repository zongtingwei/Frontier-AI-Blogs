---
article_id: 8348a6550231ffdbd1c3
source_content_hash: 772893ade04ff583dceeccc6fd21e11eb40407d91ab855eb7a8c3fc4ab87105d
source_summary_hash: 5a6dcfe1b123ac93f483817f9436c61e6c094195676bafe0921da856dbc6315e
generated_at: '2026-11-16T15:51:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Gemini 2.5 Flash is Google''s first fully

  hybrid reasoning model, giving developers the ability to turn a model''s thinking
  on or off'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 31823e3dd1bc2abf27119b55953800724d10b9e0f0ab9aa897be99792a6fdc08
---

# Gemini 2.5 Flash and Gemini 2.5 Flash Image Model Card

This report introduces Gemini 2.5 Flash and its native image (Gemini 2.5 Flash Image) and audio (Gemini 2.5 Flash Audio) capabilities. Gemini 2.5 Flash is Google's first fully hybrid reasoning model; developers can toggle thinking mode on or off and set a thinking budget to trade off quality, cost, and latency. The architecture is a sparse mixture-of-experts (MoE) Transformer supporting text, image, audio, and video input, with a 1M-token context window and 64K text output, plus 32K output each for image and audio. Pretraining data covers public web, code, images, audio, and video; post-training uses reviewed instruction fine-tuning, human preference, and tool-use data; training ran on TPUs with JAX and ML Pathways. The September 2025 preview scored 80.8% on GPQA diamond (single attempt), 75.6% on AIME 2025, 71.7% on LiveCodeBench v5, and 54.0% on SWE-Bench Verified; non-Gemini model scores are vendor-reported with differing scaffolding and setups. Gemini 2.5 Flash Image ranked first on LMArena's text-to-image and image editing leaderboards as of August 25, 2025, with preference and editing scores compared against Imagen 4 Ultra, GPT Image 1, and others. Safety coverage includes training-time and deployment-time evaluations, human and automated red teaming, and assurance assessments; automated instruction-following evaluations improved roughly 28%-30% over Gemini 2.0 Flash, with occasional preachy tone as the main safety limitation. Knowledge cutoff is January 2025.

## Practical use

Useful as the official reference for the Gemini 2.5 Flash family's input/output specifications, architecture and training overview, benchmark scores, and comparison methodology; developers can use it to judge fit for scenarios needing low-cost thinking, broad capabilities, and agentic tool calling, and to see official evaluation results and known limitations for image generation/editing and voice-agent capabilities.

## Evidence and limitations

Text evaluations cover only Gemini 2.5 Flash; non-Gemini results are vendor-reported with inconsistent scaffolding and inference settings, so comparisons are not fully equivalent. Evaluation procedures were updated from previous model cards (e.g., 8-needle MRCR v2 and SimpleQA Verified), so scores are not directly comparable across model cards; this is the December 2025 version reflecting the state at that time.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Model-Card.pdf)
