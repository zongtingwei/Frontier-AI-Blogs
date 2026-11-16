---
article_id: 6dc9219379e83e616550
source_content_hash: c909f0611f40dd65c8f3bc8c6d485847cc4b023d76a2d2d91c1246a9bde8aa37
source_summary_hash: 11733e7d51b7f5c21ed66ca43e13649340a27242116a5ec414b16f242d5c938f
generated_at: '2026-11-16T15:51:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: PaliGemma is a versatile and lightweight vision-language model (VLM)
  inspired by
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:36+00:00'
  input_hash: 84fb20e67a553c8c2bf03a377167c40e8ca86554b5f87aeff3b8256205b6228a
---

# PaliGemma 1 Model Card: A 3B Vision-Language Model

PaliGemma is a ~3 billion parameter vision-language model combining a SigLIP-So400m/14 image encoder with a Gemma-2B-initialized Transformer decoder, trained under the PaLI-3 recipe. It takes image-plus-text input and text output, is multilingual, and is intended for fine-tuning on tasks such as image and short-video captioning, VQA, text reading, object detection and segmentation. Pretraining used WebLI, CC3M-35L, VQ²A-CC3M-35L/VQG-CC3M-35L, OpenImages and WIT (WebLI filtered for sexual content, text safety, toxicity via Perspective API, and personal info via Cloud DLP API), on TPUv5e hardware with JAX/Flax/TFDS/big_vision. Reported fine-tuned benchmarks include COCO captions CIDEr 141.92 (224) / 144.60 (448), VQAv2 accuracy 83.19/85.64, TextVQA accuracy 55.47/73.15/76.48 (224/448/896), DocVQA ANLS 43.74/78.02/84.77 (higher resolution helps OCR-style document tasks), and MSR-VTT captioning CIDEr 70.54. Safety evaluations included internal red-teaming and toxicity metrics via Perspective API on FairFace subgroups, all under ~0.2%. The model is positioned primarily as a fine-tuning base; zero-shot performance may trail general-purpose models, and it is not a multi-turn chat model.

## Practical use

Offers developers and researchers using or fine-tuning PaliGemma the architecture, pretraining data composition, filtering measures, benchmark scores by resolution, and known limitations—useful for picking task-appropriate resolutions, understanding safety evaluation methods, and locating open-source fine-tuning code in the big_vision repository.

## Evidence and limitations

Reported figures are official post-fine-tuning results on specific benchmarks whose training data was explicitly removed from the pretraining set; video tasks report only a single 224-resolution result, and safety metrics rest on FairFace subgroups with a Perspective API threshold of 0.8. The card notes the model may produce wrong or outdated factual statements, lacks common-sense reasoning, may lag general models zero-shot, and the document does not guarantee downstream deployment performance.

[Source](https://ai.google.dev/gemma/docs/paligemma/model-card)
