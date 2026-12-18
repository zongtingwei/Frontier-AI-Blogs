---
article_id: f14c51ae873c7721b098
source_content_hash: e4bf1245daf8c8af8c972ecdb6804acc6a6d0f670ad24680cced74e5b4ee6812
source_summary_hash: 49a634ef8851f3e18febc80397b995ceceef0128d25b00a8053218b0c3e53871
generated_at: '2026-12-18T01:59:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: creates images from text captions for a wide range of concepts expressible
  in natural language
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:32+00:00'
  input_hash: d1e0e5cb0f48bfba75c08e24dc54893e8430acee7eeb3a9f40b982abf1aaabcb
---

# DALL·E: Creating Images from Text

This blog introduces DALL·E, a 12-billion-parameter version of GPT-3 trained on text-image pairs to generate images from natural language descriptions. It models text and images as a single token stream autoregressively, demonstrating abilities such as controlling object attributes and spatial relationships, adjusting viewpoint and 3D style, rendering text, combining unrelated concepts, and zero-shot visual reasoning. The blog notes that success rates drop markedly as the number of objects increases, and the model is sensitive to phrasing changes.

## Practical use

Useful for understanding the architecture of early text-to-image models (decoder-only transformer, discrete VAE compression, CLIP reranking) and their capability limits, including the showcased examples and evaluation approach.

## Evidence and limitations

This is an introductory page with no quantitative evaluation; the displayed examples were reranked by CLIP, taking the top 32 out of 512 samples, and the blog acknowledges sharply declining success rates in multi-object scenes. It offers no statement on whether the model was publicly available at the time.

[Source](https://openai.com/index/dall-e)
