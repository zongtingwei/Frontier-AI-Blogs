# Gemini 1.5 Technical Report: Pro and Flash Multimodal Models with Million-Token Long-Context Evaluations

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/e9cabd1672ad0d32c2aa9c4e42d04dd55b519ea1945fbc2237bcbcb24b16add0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces two Gemini 1.5 models: Gemini 1.5 Pro (a sparse MoE Transformer) and Gemini 1.5 Flash (a lighter model distilled online from Pro, optimized for efficient TPU inference). It reports that Gemini 1.5 Pro maintains >99% recall on needle-in-a-haystack retrieval up to 10M tokens for text, ~107 hours of audio (9.7M tokens), and 10.5 hours of video (9.9M tokens), with gains in long-document QA, long-video QA, and long-context ASR (e.g., 5.5% WER on 15-minute audio transcription). Gemini 1.5 Pro beats 1.0 Pro on 44 of 50 benchmarks and 1.0 Ultra on 35 of 45; it scores 85.9% on MMLU, 67.7% on MATH, and 84.1% on HumanEval. The report also covers learning Kalamang translation from a ~500-page grammar book (1.5 Pro scores 5.46/6 on MTOB English-to-Kalamang, near the 5.60 of human learners), many-shot in-context learning, planning (PDDL and natural language), and a preview of the small Flash-8B model.

## Practical use

Useful for understanding the architecture positioning of Gemini 1.5 Pro/Flash as of 2024, its long-context evaluation methods (including multi-needle, MRCR, 1H-VideoQA, and ASROB benchmark designs and results), its safety evaluation framework (policy violations, jailbreaks, prompt injection, memorization, dangerous capability tests), and specific benchmark scores for comparing similar models or reusing its evaluation designs.

## Evidence and limitations

All results are Google self-reported, and some key results (such as 10M-token retrieval and the video/audio haystack tests) used a February 2024 version of 1.5 Pro rather than the final version; the Kalamang human scoring was done by a single non-native rater, which the report acknowledges as a source of bias. Safety evaluations of memorization and prompt injection rest on specific attack setups and simulated scenarios; productivity time savings (e.g., 75% for coding) are rater estimates rather than measurements; parameter counts and training compute are undisclosed, and the data is a snapshot at release time that does not reflect the product's current state.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)
