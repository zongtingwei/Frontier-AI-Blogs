# Imagen 4 Model Card: Report of a Latent Diffusion Text-to-Image Model

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/23632fbcba0a1bb785eff161571238310410485255b435f9849326cc7b29360e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 20 May 2025

Imagen 4 is a latent diffusion text-to-image model that accepts natural language text or image input and generates high-quality images, with improvements over prior Imagen models in photorealistic composition, spelling and typography, instruction following, and color, texture, and detail. It was trained on large-scale image, text, and annotation datasets filtered for safety and quality, with AI-generated images removed, deduplication, synthetic captions from Gemini models, and filtering of unsafe captions and personal information; training was done on Google TPUs with JAX. Evaluation used GenAI-Bench human assessment (overall preference, prompt-image alignment, visual appeal) plus automatic metrics, with reported high overall-preference Elo scores; latency was measured via API, UI, or third-party estimates using median statistics and varies significantly with load and location. The report notes that numerical reasoning, scale relationships, compositional phrases, and action-type prompts remain difficult for all models; safety measures include development evaluations, independent content-safety and child-safety assessments, red teaming, and RSC release review, with mitigations including pre- and post-training filtering and SynthID watermarking.

## Practical use

Useful for understanding Imagen 4's architecture at the time, data processing pipeline, evaluation methods (including how latency was measured), and known capability gaps, supporting comparison of text-to-image models or assessment of fit for specific applications.

## Evidence and limitations

The report was published May 20, 2025 and describes its state at that time; Elo and preference results come from GenAI-Bench human evaluation, latency measurement methods were inconsistent and highly variable, and the exact composition of the training datasets was not disclosed. System-level testing after product integration had not yet been completed at the time.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf)
