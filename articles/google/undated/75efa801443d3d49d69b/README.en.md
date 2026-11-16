# Gemini 2.5 Deep Think Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/4f38096e3dffa489aeb429f85a17e07e0870ad1e8ebd480cb55bf0819515c267.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 1 August 2025

This report (published August 1, 2025) introduces Gemini 2.5 Deep Think, an enhanced reasoning model in the Gemini 2.5 family that uses parallel thinking to test multiple hypotheses simultaneously and is trained via reinforcement learning on multi-step reasoning, problem-solving, and theorem-proving data plus high-quality mathematical solution corpora. The model uses a sparse MoE architecture, accepts text, image, audio, and video input (1M token context), and outputs 192K tokens. Evaluations show: Humanity's Last Exam (no tools) 34.8%, IMO 2025 at bronze-medal level (pass@1 60.7%), AIME 2025 99.2%, and LiveCodeBench v6 87.6%, all outperforming Gemini 2.5 Pro. Under the frontier safety framework, CBRN Uplift Level 1 reached the early-warning threshold but was not confirmed to reach a CCL, and Google applied precautionary mitigations; Cyber Uplift Level 1 continuously reached the early-warning threshold; neither ML R&D nor deceptive alignment-related CCLs were reached. Known limitations include hallucinations, occasional slow or timed-out responses, a January 2025 knowledge cutoff, and occasional over-refusal of benign requests.

## Practical use

Readers can see the model's specific scores on math competition, coding, and reasoning benchmarks and the comparison methodology against Gemini 2.5 Pro, OpenAI o3, and Grok 4 (tool-free settings, sampling schemes), plus Google's complete evaluation methods, results, and deployment mitigations across the four Frontier Safety Framework risk domains (CBRN, cybersecurity, ML R&D, and deceptive alignment), useful as a reference for capability and safety assessment.

## Evidence and limitations

All capability figures are Google self-reported benchmark scores with inconsistent sampling schemes (IMO 2025 is pass@1; others from matharena.ai are best of 32) and are not directly comparable to earlier model cards; evaluations used a Deep Think implementation that differs slightly from the deployed one. Whether CBRN reached a CCL remains undetermined, and external safety testing is interim, not proof of real-world attack feasibility.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Deep-Think-Model-Card.pdf)
