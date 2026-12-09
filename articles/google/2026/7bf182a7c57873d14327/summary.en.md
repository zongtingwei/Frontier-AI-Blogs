---
article_id: 7bf182a7c57873d14327
source_content_hash: 1a1cb3adfbcf5dcafa3652d0243eeca9be0473ab7c9372a4f45378ac37cfebe7
source_summary_hash: e8515b34e185e8726bff345ddfa1ede8541941d2137fff1e0275b6cf7c742f42
generated_at: '2026-12-09T00:50:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: introducing more granular controls, transparent backgrounds, reliable
  character consistency, and high-quality multi-turn edits
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:50:56+00:00'
  input_hash: 0ee9e4cb8a3768ed3b65ff68da0f1331b07f55fef469d31d492cb06eaebe6923
---

# Nano Banana 3 image model: layer separation and precise editing controls

The blog introduces the Nano Banana 3 image model, focused on precise creative control: users can isolate single objects via click, scribble, or prompt; split flat images into background/object/text layers with inpainting of occluded content; recolor using hex codes; export transparent backgrounds; and output SVG with editable text and scene-adaptive effects. Improvements include multi-turn edit consistency, subject consistency across scenes, text rendering and in-image translation, native 1K/2K output upscaled to 4K and 8K, multi-reference-image style control, and rendering grounded in Gemini's real-world knowledge and web search. The model will be integrated into platforms such as Adobe, Figma Weave, Comfy, and Unreal Engine, with all generated or edited images carrying SynthID watermarks and C2PA Content Credentials.

## Practical use

Clarifies the model's concrete editing capabilities (layer separation, local edits, brand style control, SVG output) and API features, helping evaluate fit for design, layout, and sticker-making workflows, and explains how to verify image provenance in the Gemini app, Google Search, or SynthID Detector.

## Evidence and limitations

This is a Google official product launch blog and thus vendor self-reporting, with no third-party evaluations or quantitative comparisons; features vary by product, and some require paid subscriptions or paid API access.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3)
