---
article_id: bc37d5969edc18ccd84d
source_content_hash: 4926c64c447ffee8e527ea9fe8402b79de3447bd125a9d5e06e60663b78b460d
source_summary_hash: eda547295a38a1e33a1d4b36d4f0143f91f3e29ed2f0b8c889694943dfcb5ac7
generated_at: '2026-12-18T01:59:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: predict which out of a set of 32,768 randomly sampled text snippets,
  was actually paired with it
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:01:20+00:00'
  input_hash: 55cbea21da5f1a69700d63d4c9e131efbdae797c4848647016e15cd759c0f261
---

# CLIP: Connecting text and images

The blog introduces CLIP (Contrastive Language–Image Pre-training), which learns visual concepts from large numbers of image-text pairs on the internet; its training task is to predict, given an image, which of 32,768 randomly sampled text snippets was actually paired with it. At application time, CLIP can perform many visual classification tasks simply by supplying class names to the text encoder, without benchmark-specific optimization; OpenAI reports it matches ResNet-50's zero-shot performance on ImageNet without using its 1.28 million labeled examples, and closes the robustness gap by up to 75%. The contrastive objective was 4–10x more efficient than image-to-text methods on zero-shot ImageNet classification in small-to-medium scale experiments, adding a Vision Transformer gave a further 3x compute efficiency gain, and the best model was trained for two weeks on 256 GPUs.

## Practical use

Useful for understanding contrastive image-text zero-shot classification: a new classification task only requires class names to produce a linear classifier. The blog also reports zero-shot results on over 30 datasets and linear probe evaluations, making it a methodological reference for multimodal pre-training and robustness research.

## Evidence and limitations

The blog's self-stated limitations: CLIP performs only slightly better than random guessing on abstract or systematic tasks like counting and estimating the nearest vehicle's distance; it trails specialized models on fine-grained classification (car models, aircraft variants, flower species); it achieves only 88% zero-shot accuracy on MNIST handwritten digits (humans 99.75%); it generalizes poorly to images outside the pretraining distribution, and its zero-shot classifiers are sensitive to wording, requiring iterative prompt engineering. It also reports that when words like 'criminal' were added to FairFace labels, people aged 0–20 were classified into an unpleasant category about 32.3% of the time, dropping to about 8.7% after adding 'child'; celebrity recognition top-1 accuracy was 59.2% in a 100-way choice and 43.3% in a 1000-way choice, below existing production models. All figures are the company's own reported data at the time.

[Source](https://openai.com/index/clip)
