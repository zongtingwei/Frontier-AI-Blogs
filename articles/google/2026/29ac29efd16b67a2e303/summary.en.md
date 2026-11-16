---
article_id: 29ac29efd16b67a2e303
source_content_hash: 884e56271420c288a304f854099642951192ced87513df84a68bd147f81653cf
source_summary_hash: d48a6e8b7e056efbb670d95cc0037d8cb076509e568bfad287e66c7e5cec9a2b
generated_at: '2026-11-16T15:49:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Lyria 3.5 is a music generation system capable of synthesizing high-quality
  audio
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: 7af8841c2a73b9b49fe594d9bf5fa526de9f8af97079e7668c445ba940223ca2
---

# Lyria 3.5 Model Card

Lyria 3.5 is a music generation model that produces audio and lyrics from text prompts using latent diffusion over temporal audio latents. Training data consisted of audio annotated with text captions of varying detail, preprocessed with deduplication, safety, and quality filtering, and trained with Google TPUs, JAX, and ML Pathways. Human and automatic evaluations built with music experts tested in- and out-of-distribution representation of concepts like genre, mood, and instruments against several models including Lyria 2, showing notably improved audio fidelity and more accurate adherence to simple and complex instructions when generating lyrics; it is distributed via Google Flow Music and API under Google's generative AI prohibited use policy, with safety measures including red-teaming, dataset filtering, supervised fine-tuning, RLHF and critic-based RL, and SynthID watermarking.

## Practical use

Details the architecture, training data processing, hardware/software stack, evaluation dimensions (musical quality, vocal quality, audio fidelity, prompt adherence), and safety mitigations, useful for assessing suitability and compliance boundaries for multi-genre music generation.

## Evidence and limitations

The report gives no specific evaluation numbers, benchmark details, or data scale; results are Google's self-reported comparisons (relative to Lyria 2) without third-party verification, and training data sources are described only as audio data without disclosure. Model availability depends on distribution channels and terms of service at release.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-3-5-Model-Card.pdf)
