# PaliGemma 1 Model Card: 3B-Parameter Vision-Language Model

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/24c0c494a28d770806addc8b392691ee05dd0cb1cc652993a4af4f196b62b6d3.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

The model card describes PaliGemma, a vision-language model inspired by PaLI-3, combining the SigLIP-So400m/14 image encoder with the Gemma-2B text decoder, totaling 3 billion parameters. It takes image and text input and produces text output; pretraining data include WebLI, CC3M-35L, VQ²A-CC3M-35L/VQG-CC3M-35L, OpenImages, and WIT, with WebLI filtered for explicit imagery, text safety, toxicity (Perspective API), and personal information (Cloud DLP API). Training used TPUv5e hardware with JAX, Flax, TFDS, and big_vision; evaluation was via fine-tuning on academic benchmarks covering captioning, VQA, text reading, detection, and segmentation, e.g., VQAv2 85.64 (448 resolution), TextVQA 76.48 (896), DocVQA ANLS 84.77 (896), RefCOCO MIoU 76.94 (896), ScienceQA 95.93 (448), with document tasks (DocVQA, Infographic VQA) improving notably from 224 to 896 resolution. Safety evaluation included internal red-team testing and toxicity checks on FairFace captioning, with maximum toxicity per subgroup not exceeding 0.17%.

## Practical use

Readers can learn PaliGemma's architecture, pretraining data and filtering pipeline, and fine-tuned benchmark scores at 224/448/896 resolutions, helping choose resolutions and identify tasks (especially document and OCR) that benefit from high-resolution input; the card also documents safety evaluation methods and usage restrictions for model selection and fine-tuning decisions.

## Evidence and limitations

All results are fine-tuned academic benchmark scores, with benchmark images explicitly removed from pretraining data, and do not reflect zero-shot capability; scores depend on resolution, and document tasks are notably weaker at 224. The model is not a multi-turn chatbot and supports only single-turn image-plus-text input, and the metrics are officially reported numbers whose real-world performance needs independent verification.

[Source](https://ai.google.dev/gemma/docs/paligemma/model-card)
