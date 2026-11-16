---
article_id: 7f913cb6f92e7cb3af9a
source_content_hash: a2fba11ee7b03053e4b895d614dbcad596aa44e9019a097fbd4f11f16dbe4b9b
source_summary_hash: 1e41d4d7d223f66b64320857aafebd9520d7df85dde70cefcfc93f4d50d4e252
generated_at: '2026-11-16T15:49:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we employ a two-stage fine-tuning process. First, supervised fine-tuning
  is performed using a rich mixture of high-quality large-scale synthetic parallel
  data
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:51+00:00'
  input_hash: 24476383ac01ce744dee57af81bdc8eabb4a6079ec6138bd457d009ef50d36bc
---

# TranslateGemma Technical Report: Open Machine Translation Models Based on Gemma 3

TranslateGemma is a set of open machine translation models built from Gemma 3 (4B/12B/27B) via two-stage fine-tuning. Stage one is supervised fine-tuning on synthetic parallel data from Gemini 2.5 Flash (based on MADLAD-400, up to 10K entries per language pair, selected via MetricX 24-QE from 128 samples), SMOL and GATITOS human translation data, plus 30% general instruction data; stage two is reinforcement learning with a reward ensemble of MetricX-24-XXL-QE, Gemma-AutoMQM-QE, ChrF, a Naturalness Autorater and a general reward model, with token-level advantages for training efficiency. Automatic evaluation shows consistent improvements over baseline Gemma 3 on WMT24++ across 55 language pairs per MetricX and Comet22, e.g. 27B MetricX dropping from 4.04 to 3.09, with 12B TranslateGemma even surpassing the 27B baseline. MQM human evaluation on 10 WMT25 language pairs largely confirms the automatic trends, though en→de was tied between the two models and ja→en showed a regression from mistranslated named entities; Vistra image translation evaluation indicates multimodal capability was retained (without multimodal training data), with 27B MetricX improving from 2.03 to 1.58.

## Practical use

Shows how to do translation RL with synthetic data filtering (cheap 2-sample pre-screening plus 128-sample QE decoding), reward model ensembles and token-level advantages, and how smaller fine-tuned models can match larger baselines. The report includes a recommended translation prompt, per-language-pair MetricX scores and the full SFT language list, usable directly for reproduction or model selection.

## Evidence and limitations

Evaluation rests on WMT24++/WMT25 and Vistra benchmarks plus human MQM on limited language pairs; ja→en regressed and 12B dropped on Vistra Comet22. The claim that 27B benefits from language coverage is only a hypothesis with no direct experimental confirmation, and the multimodal evaluation used only 264 images containing single text regions with a simplified protocol.

[Source](https://arxiv.org/pdf/2601.09012)
