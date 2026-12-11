---
article_id: 697bdb4187ed92c19596
source_content_hash: 2b0fd2a6e1e523ac906705717f17d3212a61a45b745c2ed0f1297a4733895b6a
source_summary_hash: 4d32f3e7265609ad72e65b5371596ce956b18961703e3b753e4b1f875bee1ec9
generated_at: '2026-12-11T02:47:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Qwen-SVG generates vision, language, and audio using a shared representation
  written entirely in code.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T02:48:32+00:00'
  input_hash: e460534a35ebbf8e5de2c2c4b29c7076d41b08898e87462abbc5558a8e375957
---

# Qwen-SVG: Unified Vision, Language, and Audio Generation via Pure Code Representation

The Qwen-SVG framework encodes images, video, text, and audio into a single SVG code file: visuals use <path> and <linearGradient> for shapes and lighting, video uses <animateTransform> and CSS keyframes for animation, text uses <text> or stroke paths, and audio stores quantized cosine coefficients from MDCT transforms in a <cosine> element, synthesized by a JavaScript decoder. Examples include a tea scene, a butterfly animation, Chinese and English calligraphy, and speech reconstruction, with one speech sample rebuilding 73,168 samples in 107 lines of code.

## Practical use

The downloadable SVG source files can be viewed in a browser to see how code renders images, animations, subtitles, and decoded audio; the audio section details parameters like 16 kHz sampling, 64 ms window length, and 32 ms frame shift, useful for understanding code as a unified multimodal representation.

## Evidence and limitations

The blog is an official technical introduction with curated demo examples; the authors acknowledge SVG's expressive power is limited and Qwen-SVG cannot yet capture all real-world complexity, making it a preliminary exploration with no systematic comparison against other generation methods.

[Source](https://qwen.ai/blog?id=qwen-svg)
