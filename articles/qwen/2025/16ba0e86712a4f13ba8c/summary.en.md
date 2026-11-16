---
article_id: 16ba0e86712a4f13ba8c
source_content_hash: c7b5e57b49d28a18625de002f9fa7022d00431d18809d567b6e1a0a0f52150a8
source_summary_hash: a42831ccc80705c6a9b3d77823622e0cacfac2a214dedb1d5294d67c38a0cc43
generated_at: '2026-11-16T13:02:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Qwen-Image-Edit supports both low-level visual appearance editing
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:18+00:00'
  input_hash: c675120959f19d73c86dc61257dbd13fb184681a4a07f2eb1b3d885849dc2e25
---

# Qwen-Image-Edit: Image Editing with Higher Quality and Efficiency

Qwen-Image-Edit is built on the 20B Qwen-Image model and extends its text-rendering ability to image editing. It feeds the input image to Qwen2.5-VL for visual semantic control and to a VAE Encoder for visual appearance control. The blog showcases semantic and appearance editing, Chinese and English text modification, object rotation, style transfer, background and clothing changes, and chained local edits to correct calligraphy characters step by step. It states that the model achieves state-of-the-art results on multiple public image-editing benchmarks and can be tried through the Image Editing feature in Qwen Chat.

## Practical use

Useful for workflows that preserve subject semantics, make local image changes, edit poster text, create style variations, or iteratively correct generation errors.

## Evidence and limitations

The SOTA and case-study claims come from the blog and its displayed images. The original does not provide complete benchmark scores, failure rates, supported resolutions, or stability across editing instructions; demonstrations do not establish that every image will preserve all unedited regions exactly.

[Source](https://qwenlm.github.io/blog/qwen-image-edit)
