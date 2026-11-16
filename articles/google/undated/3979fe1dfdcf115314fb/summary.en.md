---
article_id: 3979fe1dfdcf115314fb
source_content_hash: 95a92c2fda23a7fb2f5ed0fdd867625ea71cec356e26e6d20fdc05edfc45e9d9
source_summary_hash: cdd73cd89c45ab6a6d1d6f5412d0ca6b3be11d67861fba97e86ea815902d0bbb
generated_at: '2026-11-16T15:52:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Imagen 4 is a latent diffusion model that generates high quality images
  from text
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: a5d1d8b42051832901c5137d98f547b8f3ff2cfed08e818b9e5a57eb1a0642eb
---

# Imagen 4 Model Card: Report of a Latent Diffusion Text-to-Image Model

Imagen 4 is a latent diffusion text-to-image model that accepts natural language text or image input and generates high-quality images, with improvements over prior Imagen models in photorealistic composition, spelling and typography, instruction following, and color, texture, and detail. It was trained on large-scale image, text, and annotation datasets filtered for safety and quality, with AI-generated images removed, deduplication, synthetic captions from Gemini models, and filtering of unsafe captions and personal information; training was done on Google TPUs with JAX. Evaluation used GenAI-Bench human assessment (overall preference, prompt-image alignment, visual appeal) plus automatic metrics, with reported high overall-preference Elo scores; latency was measured via API, UI, or third-party estimates using median statistics and varies significantly with load and location. The report notes that numerical reasoning, scale relationships, compositional phrases, and action-type prompts remain difficult for all models; safety measures include development evaluations, independent content-safety and child-safety assessments, red teaming, and RSC release review, with mitigations including pre- and post-training filtering and SynthID watermarking.

## Practical use

Useful for understanding Imagen 4's architecture at the time, data processing pipeline, evaluation methods (including how latency was measured), and known capability gaps, supporting comparison of text-to-image models or assessment of fit for specific applications.

## Evidence and limitations

The report was published May 20, 2025 and describes its state at that time; Elo and preference results come from GenAI-Bench human evaluation, latency measurement methods were inconsistent and highly variable, and the exact composition of the training datasets was not disclosed. System-level testing after product integration had not yet been completed at the time.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf)
