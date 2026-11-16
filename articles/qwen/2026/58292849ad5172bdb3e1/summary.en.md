---
article_id: 58292849ad5172bdb3e1
source_content_hash: f3c8ec221d2b2b8bce5274cb01b0d31d49daf82ca56fec99460976f7a6bccc51
source_summary_hash: faefcf58d52ac5a0952ff8a45e11d64bf402ef09ad5ecb172d96504951620b94
generated_at: '2026-11-16T07:19:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: unifies text-to-image generation and image editing in a single model,
  with just
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:17+00:00'
  input_hash: d8edb186fbe1175b2e38f4dac16991230b2353230600187a273027e12cd20df9
---

# Qwen-Image-2.1 Released: A Compact, Efficient Model Unifying Image Generation and Editing

The blog introduces the open-source Qwen-Image-2.1 model, which unifies text-to-image generation and image editing, with a visual generation component containing just 7B parameters and 32 Single-Stream DiT layers. It supports native transparent image generation and editing, extraction of RGBA subjects from photos, and a mixed-granularity attention architecture with KV cache reuse to improve inference efficiency. Editing supports up to 10 reference images and local changes guided by circles, scribbles, or separate masks, alongside improvements in portrait identity preservation, product consistency, text rendering, portrait lighting, and other aspects of image quality.

## Practical use

The features and examples cover transparent layers, composition from multiple reference images—including group portraits, virtual try-on, and interior arrangement—and local editing, helping readers assess suitability for design assets, e-commerce displays, and visual storytelling. Model weights are available on GitHub, Hugging Face, and ModelScope.

## Evidence and limitations

The claims come from the official blog, with performance comparisons based on Qwen-Image-Bench and no third-party verification provided. Editing examples are selected by the authors, actual results vary by task, and the blog provides neither detailed quantitative evaluation data nor numerical inference timings.

[Source](https://qwen.ai/blog?id=qwen-image-2.1)
