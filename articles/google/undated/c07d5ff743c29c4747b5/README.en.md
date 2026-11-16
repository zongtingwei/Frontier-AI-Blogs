# Gemini 1.0 Technical Report: Multimodal Model Family Ultra, Pro, and Nano

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/e2ed7c48914289faf666fcbb1de0fcde5d4ec9ae30fe8f28ae8c1f672b9e7765.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces Google's Gemini 1.0 multimodal model family, based on Transformer decoders with 32K context, jointly pretrained on image, audio, video, and text data. It comes in three sizes: Ultra for highly complex tasks, Pro balancing performance and deployment, and Nano (1.8B/3.25B, distilled and 4-bit quantized for on-device use). Training used TPUv4/TPUv5e, with redundant in-memory replicas and deterministic infrastructure raising goodput on the largest training jobs from 85% to 97%. Evaluations showed Gemini Ultra set then-best results on 30 of 32 benchmarks, scoring 90.04% on MMLU (chain-of-thought sampling with uncertainty routing) as the first human-expert-level model, 62.4% on MMMU, and then-best scores across 9 image, 6 video, and 5 speech benchmarks. Post-training included SFT, reward models, and RLHF, distinguishing Apps variants for Gemini/Gemini Advanced from API variants for AI Studio and Cloud Vertex AI; the report also covers factuality mitigations, instruction following, tool use, multilinguality (WMT23 average BLEURT 74.4), and responsible deployment processes including impact assessment, safety policies, red teaming, and dangerous capability evaluation.

## Practical use

Useful for understanding the positioning and architecture of the three Gemini 1.0 sizes, TPU training infrastructure and goodput optimization, per-benchmark scores and evaluation setups (including prompting and data decontamination), and Google's post-training and safety evaluation processes; it serves as a reference for writing model cards and technical reports.

## Evidence and limitations

Results are Google self-reported; some comparisons were collected via APIs in November 2023, and some benchmarks suffered contamination (the report concedes HellaSwag was affected and reports only decontaminated 10-shot results). The high MMLU score relies on a specific uncertainty-routed sampling strategy; image benchmarks mostly compare zero-shot against fine-tuned models under unequal conditions; audio was not evaluated for Ultra; Nano clearly trails larger models; all numbers reflect the model version at publication.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf)
