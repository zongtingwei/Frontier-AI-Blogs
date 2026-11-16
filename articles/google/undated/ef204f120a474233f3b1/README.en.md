# Gemini 4 Argon Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/562cd3c5deddf75dd2aff7a59dcf6dcc273277eae7d82fe957b6a607d84f7763.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 13 October 2026

The report describes Gemini 4 Argon, a natively multimodal reasoning model built on a sparse mixture-of-experts (MoE) Transformer, supporting text, image, audio, and video inputs with up to 1M total input/output context tokens. It was trained on Google TPUs with JAX and ML Pathways on public web, code, licensed, user, and synthetic data with deduplication and safety/quality filtering, and is positioned for enterprise knowledge tasks (software engineering, legal, finance) and cyber defense, with a knowledge cutoff of March 2026. Evaluations cover agentic coding, ML engineering, computer use, multimodal, long-context, and cybersecurity; internal automated evaluations show multimodal content safety improvements over Gemini 3.1 Pro (Image-to-Text -9.29pp, lower is better), unjustified refusals reduced by 9.60pp, and refusal tone improved by 5.50pp, with expert red-teaming and child safety meeting release gates. Under the April 2026 Frontier Safety Framework, all three thresholds (CBRN biological, cybersecurity, and deception/situational awareness) were assessed as "cannot rule out" the CCL being reached, with residual risk judged below threshold via official safety cases and mitigations; harmful manipulation and ML R&D CCLs were not reached.

## Practical use

Documents the model's architecture, training data and processing, release channels, known limitations (hallucination, occasional timeouts, knowledge cutoff), automated safety evaluation figures, and official FSF capability threshold determinations, useful for model selection and risk assessment.

## Evidence and limitations

Evaluation results are Google self-reported, primarily from automated rather than human or red-team evaluations, and are not directly comparable to earlier model cards due to methodology changes; specific benchmark scores appear as charts without numerical values on this page. The "cannot rule out CCL" conclusions rely on official safety cases and mitigations, and product and policy statements reflect the October 2026 report date.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Argon-Model-Card.pdf)
