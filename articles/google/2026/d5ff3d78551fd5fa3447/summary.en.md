---
article_id: d5ff3d78551fd5fa3447
source_content_hash: eaa7a214388a9fe5c8878089c877d446bd36484b6fd9009d5eb70304a999eb0f
source_summary_hash: e9d58192883e51756b23978198b11989a81964adfc2733cb94bd1f90af3b8842
generated_at: '2026-12-16T04:07:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Lyria 4 is a music generation system capable of synthesizing and editing
  high-quality
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:52+00:00'
  input_hash: 2a0f7ef49b1ca990b80fd64e5f28481dddf4f9c410daf409ab0509113a8b0953
---

# Lyria 4 Model Card

Lyria 4 is a generative system that synthesizes and edits high-quality music from text and audio prompts, outputting both audio (music) and text (lyrics). It uses latent diffusion over temporal audio latent representations, trained on audio data annotated with text of varying detail, preprocessed with deduplication, safety, and quality filtering, using Google TPUs with JAX and ML Pathways. Evaluation combined human and automatic methods with music experts to test in-distribution and out-of-distribution handling of genre, mood, and instruments; compared with Lyria 3.5, Lyria 4 shows significant gains in overall preference, audio fidelity, and coherence, with fewer vocal hallucinations and pronunciation issues. The report was released in December 2026, with distribution via Google Flow Music, Gemini App, Google AI Studio, Gemini API, and Gemini for business (private preview).

## Practical use

Serves as the official reference for Lyria 4's architecture, training data and hardware/software setup, evaluation dimensions (audio quality, coherence, vocal quality, audio fidelity, prompt adherence), and known usage limits—useful when integrating the API or assessing output quality boundaries.

## Evidence and limitations

The report is an official self-description with no specific numerical evaluation results; audio length is limited to 45 seconds to about 5 minutes (default output up to 3 minutes), only text and audio inputs are accepted, and vocal uploads may be restricted by region and safety policy. Frontier safety assessment was inferred indirectly from Gemini 3.1 Pro and Gemini 3.7 Flash results rather than a dedicated T/CCL evaluation of Lyria 4; mitigations include dataset filtering, SFT, RL from human and critic feedback, and SynthID watermarking.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-4-Model-Card.pdf)
