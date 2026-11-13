---
article_id: e342957d6c0827498b8f
source_content_hash: d041e46e85c27b8608b2968ba991d72368e99d1cf704cf7080987562f2e5a730
source_summary_hash: 3738358c8e8964168be8c03dce9ba8d251f5d88a951026ecea5981f9a822cab9
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we pre-process raw images by resizing to a low resolution and reshaping
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: a168625d526d846d95f5a9299cc65e33c444bc6e2f018fa89eec86599e152496
---

# iGPT: Learning Image Representations through Generative Pretraining from Pixels

The report studies learning image representations without explicitly encoding two-dimensional spatial structure by flattening low-resolution images into one-dimensional sequences and using a Transformer for autoregressive pixel prediction or BERT-style masked prediction; to control dense-attention costs, images are resized to side lengths of 32, 48, or 64 pixels, and a clustered 512-color palette compresses each pixel into one token. Models are pretrained on unlabeled ImageNet and evaluated with linear probes, full-model fine-tuning, and classification with few labels: iGPT-L achieves 96.3% linear-probe accuracy and 99.0% fine-tuning accuracy on CIFAR-10, the best fixed representations usually occur in middle layers, and lower generative loss accompanies better representations. Using an additional 100 million filtered web images, iGPT-XL reaches 72.0% linear-probe accuracy on ImageNet by concatenating five layers into 15,360-dimensional features, but requires more parameters and computation; with only 40 CIFAR-10 labels, linear classification achieves 73.2% accuracy versus just 42.1% for direct fine-tuning, showing that large models can still severely overfit with extremely few labels.

## Practical use

The report provides a comprehensive evaluation approach for studying whether pixel prediction produces transferable representations. Intermediate-layer probing, joint fine-tuning with generative and classification objectives, and comparisons of fixed features against full-model fine-tuning with few labels offer useful experimental designs.

## Evidence and limitations

Results primarily use low-resolution inputs, and the quadratic cost of dense attention limits scaling to higher resolutions; the 72.0% ImageNet result uses extra data and multilayer concatenation, so it is not directly equivalent to methods using a single layer and the same amount of data. Performance with extremely few labels still trails the best specialized semi-supervised methods reported in the paper, which also contains inconsistent statements about model parameter counts.

[Source](https://cdn.openai.com/papers/Generative_Pretraining_from_Pixels_V2.pdf)
