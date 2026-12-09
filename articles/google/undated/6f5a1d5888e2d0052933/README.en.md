# PaliGemma 2 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/ccae096c57836b64dc0bec57f6259ed899a2f0f87d0cdc7f3f49a36708131997.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

The report describes PaliGemma 2, a family of vision-language models combining a Gemma 2 Transformer decoder (2B/9B/27B) with a SigLIP-So400m/14 image encoder, trained following the PaLI-3 recipe. Inputs are image plus text and outputs are text such as captions, answers, bounding box coordinates, or segmentation tokens, with multilingual support. Pretraining used WebLI, CC3M-35L, VQ²A-CC3M-35L/VQG-CC3M-35L, OpenImages, and WIT with multiple filters (pornography, text safety, toxicity via Perspective API, personal data via Cloud DLP API) on TPUv5e with JAX, Flax, TFDS, and big_vision; evaluation fine-tuned models on academic tasks (plus separately trained mix models), reporting 3B/10B/28B at 224/448 resolution on evaluation images explicitly removed from pretraining data, with representative results including DocVQA 76.1, ChartQA(avg) 85.1, TextVQA 76.2, AI2D 84.6, and ScienceQA 98.6 for the 448-28B model; safety assessment used FairFace plus Perspective API (threshold 0.8), with maximum per-subgroup toxicity mostly between 0.19% and 0.39%.

## Practical use

Gives developers and researchers fine-tuning PaliGemma 2 the architecture, training data composition, guidance on size and resolution selection, and benchmark scores; document, chart, and OCR tasks (DocVQA, ChartQA, ST-VQA) improve notably at high resolution; fine-tuning and inference code is available in the big_vision repository.

## Evidence and limitations

The model is a general pretrained model intended for fine-tuning and may underperform general conversational models out of the box or zero-shot; it supports only single-turn image-plus-text input and is not a multi-turn chatbot; it inherits Gemma 2 limitations such as difficulty with complex open-ended tasks, commonsense reasoning, and factual accuracy; human bias assessment uses perception attributes, benchmark scores are meaningful only on their respective datasets, and results at 28B scale are not reported for some tasks such as video benchmarks.

[Source](https://ai.google.dev/gemma/docs/paligemma/model-card-2)
