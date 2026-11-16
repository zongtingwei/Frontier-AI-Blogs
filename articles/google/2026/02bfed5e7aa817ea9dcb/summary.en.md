---
article_id: 02bfed5e7aa817ea9dcb
source_content_hash: 578bdc2d3353955c1db09b8ad0d3860ab8c04e7eac5d732a41442a0b3dc140b3
source_summary_hash: b83cb9524da1c0797be284863e17e1856379d12c3c5602c846bbf4aa5aa619fd
generated_at: '2026-11-16T12:42:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: nearly 5x cheaper across the shared benchmark suite than Gemini 3.5
  Flash-Lite
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:38+00:00'
  input_hash: 305a066d6ca8354383d56b95fd277c8a159b8e2ff64c8e5c44cb914d00bd5d94
---

# Gemini Decisions API: Fast, Calibrated Multimodal Decisions

The blog introduces the Gemini Decisions API, powered by the Gemini Decision 1 model (gemini-decision-1), for closed-set decisions such as tool selection, policy checks, and model routing. Instead of generating answer text token by token, the model scores candidate options in a single forward pass, supporting a shared multimodal input across text, images, audio, video, and PDFs (up to 256K tokens) with up to 1,000 independent questions, at 150-250 ms end-to-end latency, $0.10 per 1M input tokens, and zero output-token billing. Three question types are offered: noul (yes/no), choice (2-255 options), and score (ordered rubric), each answer carrying a confidence score from 0 to 1.

## Practical use

Developers can use the API as a low-latency control plane for intent routing, multimodal checks, and rubric grading without training custom classifiers; the docs include Python, JavaScript, and REST guides, sample apps, and ecosystem integrations.

## Evidence and limitations

The official report claims it is nearly 5x cheaper than Gemini 3.5 Flash-Lite with the Interactions API across the shared benchmark suite; that comparison applies only to that benchmark set. Latency figures describe 50-100 ms median model compute with contexts up to 16K tokens; behavior on larger contexts is not stated.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api)
