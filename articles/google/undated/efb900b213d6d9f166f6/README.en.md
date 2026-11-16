# Gemma 3 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/8ad58fa911c652575b5a5eae0ee1409d321ab707efb8f83b728d214dcddc5b0f.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 14 August 2025

The model card describes Google DeepMind's Gemma 3 open model family, with 270M, 1B, 4B, 12B, and 27B sizes, all releasing pretrained and instruction-tuned weights and handling text and image input with text output. Images are normalized to 896x896 and encoded as 256 tokens; 4B/12B/27B support 128K-token context and 1B/270M 32K; training data covers 140+ languages with an August 2024 knowledge cutoff, and training token counts are 6, 2, 4, 12, and 14 trillion respectively. Training used TPUs (v4p/v5p/v5e) with JAX and ML Pathways; benchmarks include the instruction-tuned 27B scoring 42.4 on GPQA Diamond, 95.9 on GSM8K, 67.5 on MMLU Pro, and 64.9 on MMMU, while only a few basic benchmarks are reported for the 270M model. Safety measures include CSAM filtering, sensitive data filtering, and red teaming, with reported improvements over prior Gemma models in child safety, content safety, and representational harms.

## Practical use

Lets readers compare specific benchmark scores across Gemma 3 sizes and review context lengths, input/output formats, and training configurations, informing deployment choices (laptop, desktop, or own cloud) and data and safety assessment before fine-tuning.

## Evidence and limitations

Benchmark scores are official self-reported results, and instruction-tuned and pretrained versions use different evaluation setups; safety evaluation used only English prompts. The report itself notes the models may produce wrong or outdated facts, are affected by training data bias, and have limited capability on open-ended complex tasks.

[Source](https://ai.google.dev/gemma/docs/core/model_card_3)
