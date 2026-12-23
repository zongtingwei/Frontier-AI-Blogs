# Lyria 4 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/9a6acb95521daa69604a6d7f44fb7a34921e8bd3b6e237de001677f5a9e768c6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-18

This report introduces Lyria 4, a system that generates and edits high-quality music from text and audio prompts, outputting audio and lyrics. It uses latent diffusion over temporal audio latents, is trained on deduplicated, safety- and quality-filtered audio data with text captions of varying detail, and runs on Google TPUs with JAX and ML Pathways; it is distributed via Google Flow Music, the Gemini App, Google AI Studio, the Gemini API, Gemini for business (Private Preview), and YouTube. Human and automated evaluations with music experts tested in-distribution and out-of-distribution prompts on concepts like genre, mood, and instruments, comparing Lyria 4 with several models including Lyria 3.5 across music quality/aesthetics, coherence, vocal quality, audio fidelity, and prompt adherence; results show significant gains in overall preference, audio fidelity, and coherence, with fewer vocal hallucinations and pronunciation issues. Known limits include generation/editing lengths of 45 seconds to about 5 minutes (default max 3 minutes), text and audio as the only accepted inputs (no image or video), and possible regional or policy restrictions on uploading audio containing vocals, including restrictions on minors' voices; safety work included red-teaming, ethical/safety review, dataset filtering, supervised fine-tuning, RLHF with reviewer feedback, SynthID watermarking, and a frontier safety assessment inferring via Gemini 3.1 Pro and Gemini 3.7 Flash evaluations that Lyria 4 is unlikely to reach any T/CCL level.

## Practical use

Readers can assess the model's architecture, inputs/outputs, training data and stack, distribution channels, evaluation methods, and usage limits to judge suitability for scenarios such as generating and editing 45-second to ~5-minute audio, plus safety and compliance requirements.

## Evidence and limitations

The report is Google-published and evaluations are company-reported; comparisons with Lyria 3.5 rely on human and automated evaluation without specific numbers. The frontier safety conclusion is inferred indirectly from Gemini 3.1 Pro and Gemini 3.7 Flash evaluations rather than direct testing of Lyria 4, and the model card may be revised as the model updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-4-Model-Card.pdf)
