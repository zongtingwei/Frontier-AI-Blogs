# PaliGemma 2 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/61e5f86945938f719d1e66e7c24f978376dbfc14d6e213c565e8774a26a06396.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

PaliGemma 2 is an update of the PaliGemma vision-language model incorporating Gemma 2's language capabilities. Its architecture pairs a Transformer decoder (2B, 9B, 27B parameters) with a SigLIP-So400m/14 image encoder, follows the PaLI-3 training recipe, and takes image-plus-text input with text output in multiple languages. Pretraining uses WebLI plus CC3M-35L, VQ²A-CC3M-35L/VQG-CC3M-35L, OpenImages, and WIT, filtered for pornographic content, text safety, toxicity (Perspective API), and personal information (Cloud DLP API); training used TPUv5e with JAX, Flax, TFDS, and big_vision. Evaluation covers ~40 academic benchmarks with task-specific fine-tuning, reported at 224/448 resolutions and 3B/10B/28B scales (e.g., 448-28B: DocVQA val 76.1, TextVQA val 76.2, ScienceQA 98.6), plus table recognition, OCR, and radiology-report benchmarks, with safety evaluation including human review and toxicity via Perspective API (threshold 0.8) on FairFace. The model is intended mainly for fine-tuning, not conversational use.

## Practical use

Helps developers and researchers understand PaliGemma 2's architecture, data sources, and filtering pipeline, and pick a configuration by task, resolution, and scale. Fine-tuning and inference code is available in the big_vision GitHub repo for direct experimentation.

## Evidence and limitations

Designed as a fine-tuning base model, so out-of-the-box or zero-shot performance may trail general-purpose models; it inherits Gemma 2 limitations (weak open-ended complex tasks, nuanced semantics, and commonsense reasoning) and can produce incorrect or outdated facts. It supports single-turn image-text input only, is not a multi-turn chatbot, and benchmark results reflect task-fine-tuned performance rather than general ability.

[Source](https://ai.google.dev/gemma/docs/paligemma/model-card-2)
