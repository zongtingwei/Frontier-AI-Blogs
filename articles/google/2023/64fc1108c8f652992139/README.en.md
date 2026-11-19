# PaLM 2 Technical Report

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/485141e0b2073dc11b3926eb8e7736789f87faba85219a311bd6fa20a462f120.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-09-13

Google's PaLM 2 technical report (May 2023 version) describes a Transformer-based language model trained with mixed pretraining objectives, validating compute-optimal scaling with roughly 1:1 growth of data size and model parameters at larger compute scales. Training data substantially increases non-English share over PaLM, covering hundreds of languages plus parallel corpora. The PaLM 2 family (S, M, L) outperforms PaLM: BIG-Bench Hard 3-shot CoT average 78.1 vs 65.2, MGSM 8-shot CoT 72.2, TyDi QA no-context average F1 40.3, passing C2-level language proficiency exams in all tested languages (simulated conditions, not official results). In translation, MQM human ratings on WMT21 Chinese-English and English-German beat both PaLM and Google Translate at the time. The report also covers responsible AI evaluations: memorization analysis, inference-time toxicity token control, and BBQ generative QA bias.

## Practical use

Useful for understanding compute-optimal scaling experiments (isoFLOP curve fitting), the effect of multilingual data mix on downstream capabilities, and technical details like toxicity token control and canary memorization measurement. The per-benchmark evaluation setups (few-shot, CoT, self-consistency sampling paths) can serve as a reference for designing LLM evaluation schemes.

## Evidence and limitations

Results apply to pretrained models rather than user products; Google explicitly states product performance will not exactly match the reported numbers, and the language exam scores are simulated estimates, not official certification. Footnotes note WinoGrande, ARC, DROP, and COPA are included in the Flan instruction-tuning mixture (models saw training data), possibly affecting ARC-C and some reasoning results; StrategyQA and CSQA use CoT + self-consistency but are not listed as overlapping with Flan training data. Responsible AI measures like toxicity rely on automated signals such as Perspective API, which have cross-language performance gaps and measurement bias.

[Source](https://arxiv.org/pdf/2305.10403)
