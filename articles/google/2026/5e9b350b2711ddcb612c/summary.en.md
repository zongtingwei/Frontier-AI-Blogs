---
article_id: 5e9b350b2711ddcb612c
source_content_hash: b7203d14c49932d6bc95a6729f6f46b0064ca3ffa2ac58b07b9fd4e7dbe36104
source_summary_hash: 25dde2163823e069f3ae35337c239be9ffa19343c2350849b07464777ef61ea8
generated_at: '2026-11-16T15:49:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Lyria 3 improved significantly compared to Lyria 2 on audio fidelity
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: ed1c6e351802e339596eed6a2fc8867135ad98ac04c83de5077b03ad0cce63c8
---

# Lyria 3 Model Card

The report introduces Lyria 3, a music generation system that synthesizes high-quality music audio from text prompts and outputs lyrics, using a latent diffusion architecture applied to temporal audio latent representations. Training used audio datasets with text annotations of varying detail, filtered for deduplication, safety, and quality, on Google TPUs with JAX and ML Pathways. An evaluation framework co-developed with music experts compared Lyria 3 to several models including Lyria 2 across music quality and aesthetics, vocal quality, audio fidelity, and prompt adherence; Lyria 3 showed significantly improved audio fidelity over Lyria 2 and more accurate adherence to both simple and complex instructions when generating with lyrics. The report covers distribution via Gemini App, Google Cloud/Vertex AI, and YouTube, plus prohibited uses and safety measures.

## Practical use

Developers can learn Lyria 3's input/output formats, architecture, training data processing, distribution channels, prohibited-use policies, and safety mitigations (such as data filtering, SFT, RLHF, and SynthID watermarking), helping them assess compliance and known limitations before using the API.

## Evidence and limitations

The report does not disclose training data size, model parameter counts, training date details, or specific numerical evaluation benchmark results; evaluations are Google-reported human and automated comparisons limited to the stated dimensions. The model card covers Lyria 3 and subsequent versions and may change with updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-3-Model-Card.pdf)
