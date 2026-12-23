---
article_id: d5ff3d78551fd5fa3447
source_content_hash: 35445a32f1e6751a14e4e7399ef487c3758f56f746b71a8de6866281f6a89dbb
source_summary_hash: 9e1dc3c28056ba5010330c55ad17027a36ead6a13a466cc4462ff3279e8401af
generated_at: '2026-12-23T04:54:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Lyria 4 improved significantly on overall preference, audio fidelity,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T04:54:25+00:00'
  input_hash: b9b15bcfe4c7f93cc3356cc549bfc7b0722dcc1e7d73f4d49bc8b1360eef15cc
---

# Lyria 4 Model Card

This report introduces Lyria 4, a system that generates and edits high-quality music from text and audio prompts, outputting audio and lyrics. It uses latent diffusion over temporal audio latents, is trained on deduplicated, safety- and quality-filtered audio data with text captions of varying detail, and runs on Google TPUs with JAX and ML Pathways; it is distributed via Google Flow Music, the Gemini App, Google AI Studio, the Gemini API, Gemini for business (Private Preview), and YouTube. Human and automated evaluations with music experts tested in-distribution and out-of-distribution prompts on concepts like genre, mood, and instruments, comparing Lyria 4 with several models including Lyria 3.5 across music quality/aesthetics, coherence, vocal quality, audio fidelity, and prompt adherence; results show significant gains in overall preference, audio fidelity, and coherence, with fewer vocal hallucinations and pronunciation issues. Known limits include generation/editing lengths of 45 seconds to about 5 minutes (default max 3 minutes), text and audio as the only accepted inputs (no image or video), and possible regional or policy restrictions on uploading audio containing vocals, including restrictions on minors' voices; safety work included red-teaming, ethical/safety review, dataset filtering, supervised fine-tuning, RLHF with reviewer feedback, SynthID watermarking, and a frontier safety assessment inferring via Gemini 3.1 Pro and Gemini 3.7 Flash evaluations that Lyria 4 is unlikely to reach any T/CCL level.

## Practical use

Readers can assess the model's architecture, inputs/outputs, training data and stack, distribution channels, evaluation methods, and usage limits to judge suitability for scenarios such as generating and editing 45-second to ~5-minute audio, plus safety and compliance requirements.

## Evidence and limitations

The report is Google-published and evaluations are company-reported; comparisons with Lyria 3.5 rely on human and automated evaluation without specific numbers. The frontier safety conclusion is inferred indirectly from Gemini 3.1 Pro and Gemini 3.7 Flash evaluations rather than direct testing of Lyria 4, and the model card may be revised as the model updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-4-Model-Card.pdf)
