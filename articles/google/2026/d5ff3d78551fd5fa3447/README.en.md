# Lyria 4 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f95af713c5c90d0eb6de470e3bb53c5f92b119c8a223897d4cde94e80a36b5e8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-18

Lyria 4 is a generative system that synthesizes and edits high-quality music from text and audio prompts, outputting both audio (music) and text (lyrics). It uses latent diffusion over temporal audio latent representations, trained on audio data annotated with text of varying detail, preprocessed with deduplication, safety, and quality filtering, using Google TPUs with JAX and ML Pathways. Evaluation combined human and automatic methods with music experts to test in-distribution and out-of-distribution handling of genre, mood, and instruments; compared with Lyria 3.5, Lyria 4 shows significant gains in overall preference, audio fidelity, and coherence, with fewer vocal hallucinations and pronunciation issues. The report was released in December 2026, with distribution via Google Flow Music, Gemini App, Google AI Studio, Gemini API, and Gemini for business (private preview).

## Practical use

Serves as the official reference for Lyria 4's architecture, training data and hardware/software setup, evaluation dimensions (audio quality, coherence, vocal quality, audio fidelity, prompt adherence), and known usage limits—useful when integrating the API or assessing output quality boundaries.

## Evidence and limitations

The report is an official self-description with no specific numerical evaluation results; audio length is limited to 45 seconds to about 5 minutes (default output up to 3 minutes), only text and audio inputs are accepted, and vocal uploads may be restricted by region and safety policy. Frontier safety assessment was inferred indirectly from Gemini 3.1 Pro and Gemini 3.7 Flash results rather than a dedicated T/CCL evaluation of Lyria 4; mitigations include dataset filtering, SFT, RL from human and critic feedback, and SynthID watermarking.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-4-Model-Card.pdf)
