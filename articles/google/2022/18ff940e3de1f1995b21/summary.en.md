---
article_id: 18ff940e3de1f1995b21
source_content_hash: 47f30402cb444e6bd377e218251ab0f2462d40852d7b34edf21eae4eddea8671
source_summary_hash: 7da4105282d6de0c79e63df6b4089b1f071f0416bc2c966c3ce0b1fcceee838c
generated_at: '2026-11-16T11:27:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Imagen is a Diffusion model, which learns to convert a pattern of random
  dots to images.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:55+00:00'
  input_hash: e727e9f7f81ddec663c44e7e40639d85b74d5e575a1b4bbd0fb4e89e30e76273
---

# How Imagen and Parti Generate Photorealistic Images from Text

The blog compares two text-to-image approaches then under development at Google Research: Imagen uses diffusion to turn random dots into images and progressively increase resolution, while Parti represents images as code sequences and converts text prompts into those codes to generate images. Both use Transformers to represent text, but struggle with object counts, spatial relationships and details in complex prompts; the team was using identifiable watermarks and investigating biases and possible mitigations.

## Practical use

The article helps readers distinguish diffusion-based generation from image-code sequence generation and provides reference points for quality checks involving counts, spatial layouts and complex descriptions.

## Evidence and limitations

This is an overview of the mechanisms, without quantitative performance comparisons. Watermarks and bias experiments do not establish that risks have been eliminated, and interactive generation and editing through text were future research directions at the time.

[Source](https://blog.google/innovation-and-ai/technology/research/how-ai-creates-photorealistic-images-from-text)
