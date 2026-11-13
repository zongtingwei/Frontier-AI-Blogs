---
article_id: 37b1c9a41d5c3da582c2
source_content_hash: 4b9a4fb23b6c7d3aad849127865a1b13ecae2d155632c77f1b1e52421b226f4e
source_summary_hash: b936710fabac88def5130fd485332e1aaf84e3292b2e22cc78590025389ea132
generated_at: '2026-11-13T15:53:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: that the best features often lie in the middle of the network.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 03ee5e046da30c20af79602cfcf613f42babf7fa74c997386e8f05ee291fc7b5
---

# Generative Pretraining from Pixels: Learning and Evaluating iGPT Image Representations

The report tests whether pixel prediction learns transferable image representations by downsampling images, flattening them into one-dimensional sequences, and training Transformers through autoregressive or masked prediction without ImageNet labels, then evaluating frozen-feature linear classifiers, full-model fine-tuning, and classification with few labels; to reduce attention costs, it uses color clustering for low-resolution inputs and VQ-VAE compression for higher resolutions, with the largest model, iGPT-L, containing about 1.4 billion parameters. Reported linear-evaluation and full-model fine-tuning accuracies are 96.3% and 99.0% on CIFAR-10 and 82.8% and 88.5% on CIFAR-100, respectively; ImageNet linear evaluation reaches 69.0% using VQ-VAE and concatenated features from 11 layers, while CIFAR-10 linear classification with just 4 labels per class reaches 73.2%, below FixMatch at the time. The best classification features typically occur in the middle of the network, lower generative loss and larger models accompany better representations, and masked prediction trails autoregressive prediction in linear evaluation with a smaller gap after fine-tuning, but results are constrained by resolution, feature dimensionality, and compute budgets, while full-model fine-tuning readily overfits with very few labels.

## Practical use

The report offers an experimental reference for studying generative objectives and visual representations, particularly comparisons of linear evaluation with full-model fine-tuning, feature quality across layers, and frozen-feature classification with few labels. It also demonstrates the need to control input resolution, feature dimensionality, and parameter count when comparing models.

## Evidence and limitations

Findings are limited to the reported image-classification benchmarks and do not directly generalize to other vision tasks; iGPT-L has about 2–3 times as many parameters as similarly performing ImageNet models and higher computational requirements, while dense attention scales quadratically with sequence length. The 69.0% ImageNet result depends on VQ-VAE, which introduces local spatial structure, and multilayer feature concatenation rather than single-layer features learned directly from pixels, and CIFAR-100 fine-tuning did not outperform the listed AutoAugment and EfficientNet results.

[Source](https://cdn.openai.com/papers/Generative_Pretraining_from_Pixels_V1_ICML.pdf)
