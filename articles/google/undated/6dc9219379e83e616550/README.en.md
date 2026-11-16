# PaliGemma 1 Model Card: A 3B Vision-Language Model

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/dece8a3374eb4403ea766427ea410429354bbad40baab6ba2259e5c0a18b74cc.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

PaliGemma is a ~3 billion parameter vision-language model combining a SigLIP-So400m/14 image encoder with a Gemma-2B-initialized Transformer decoder, trained under the PaLI-3 recipe. It takes image-plus-text input and text output, is multilingual, and is intended for fine-tuning on tasks such as image and short-video captioning, VQA, text reading, object detection and segmentation. Pretraining used WebLI, CC3M-35L, VQ²A-CC3M-35L/VQG-CC3M-35L, OpenImages and WIT (WebLI filtered for sexual content, text safety, toxicity via Perspective API, and personal info via Cloud DLP API), on TPUv5e hardware with JAX/Flax/TFDS/big_vision. Reported fine-tuned benchmarks include COCO captions CIDEr 141.92 (224) / 144.60 (448), VQAv2 accuracy 83.19/85.64, TextVQA accuracy 55.47/73.15/76.48 (224/448/896), DocVQA ANLS 43.74/78.02/84.77 (higher resolution helps OCR-style document tasks), and MSR-VTT captioning CIDEr 70.54. Safety evaluations included internal red-teaming and toxicity metrics via Perspective API on FairFace subgroups, all under ~0.2%. The model is positioned primarily as a fine-tuning base; zero-shot performance may trail general-purpose models, and it is not a multi-turn chat model.

## Practical use

Offers developers and researchers using or fine-tuning PaliGemma the architecture, pretraining data composition, filtering measures, benchmark scores by resolution, and known limitations—useful for picking task-appropriate resolutions, understanding safety evaluation methods, and locating open-source fine-tuning code in the big_vision repository.

## Evidence and limitations

Reported figures are official post-fine-tuning results on specific benchmarks whose training data was explicitly removed from the pretraining set; video tasks report only a single 224-resolution result, and safety metrics rest on FairFace subgroups with a Perspective API threshold of 0.8. The card notes the model may produce wrong or outdated factual statements, lacks common-sense reasoning, may lag general models zero-shot, and the document does not guarantee downstream deployment performance.

[Source](https://ai.google.dev/gemma/docs/paligemma/model-card)
