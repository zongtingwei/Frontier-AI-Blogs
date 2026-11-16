# TranslateGemma Technical Report: Open Machine Translation Models Based on Gemma 3

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ef250166bd0b2249b43b4438aea93fa135e2d19a30c22d37e5a382d5d12e969b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-01-21

TranslateGemma is a set of open machine translation models built from Gemma 3 (4B/12B/27B) via two-stage fine-tuning. Stage one is supervised fine-tuning on synthetic parallel data from Gemini 2.5 Flash (based on MADLAD-400, up to 10K entries per language pair, selected via MetricX 24-QE from 128 samples), SMOL and GATITOS human translation data, plus 30% general instruction data; stage two is reinforcement learning with a reward ensemble of MetricX-24-XXL-QE, Gemma-AutoMQM-QE, ChrF, a Naturalness Autorater and a general reward model, with token-level advantages for training efficiency. Automatic evaluation shows consistent improvements over baseline Gemma 3 on WMT24++ across 55 language pairs per MetricX and Comet22, e.g. 27B MetricX dropping from 4.04 to 3.09, with 12B TranslateGemma even surpassing the 27B baseline. MQM human evaluation on 10 WMT25 language pairs largely confirms the automatic trends, though en→de was tied between the two models and ja→en showed a regression from mistranslated named entities; Vistra image translation evaluation indicates multimodal capability was retained (without multimodal training data), with 27B MetricX improving from 2.03 to 1.58.

## Practical use

Shows how to do translation RL with synthetic data filtering (cheap 2-sample pre-screening plus 128-sample QE decoding), reward model ensembles and token-level advantages, and how smaller fine-tuned models can match larger baselines. The report includes a recommended translation prompt, per-language-pair MetricX scores and the full SFT language list, usable directly for reproduction or model selection.

## Evidence and limitations

Evaluation rests on WMT24++/WMT25 and Vistra benchmarks plus human MQM on limited language pairs; ja→en regressed and 12B dropped on Vistra Comet22. The claim that 27B benefits from language coverage is only a hypothesis with no direct experimental confirmation, and the multimodal evaluation used only 264 images containing single text regions with a simplified protocol.

[Source](https://arxiv.org/pdf/2601.09012)
