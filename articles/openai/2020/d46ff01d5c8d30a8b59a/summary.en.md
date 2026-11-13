---
article_id: d46ff01d5c8d30a8b59a
source_content_hash: fb5150ecf1ffeae60613c6e33d4bf39dae0fb0dd48d561679f83d9d84d474a63
source_summary_hash: f69f7613177c8523326c54fbd524b00a15d7022c3f2288f55a0c0a1de14e0483
generated_at: '2026-11-13T10:50:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our next result establishes the link between generative performance
  and feature quality.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: 163762cc3874d36691d542886503b568d294a57fb3a567599c7a41e7fd950b66
---

# Image GPT

The article applies the GPT-2 architecture directly to pixel sequence prediction, showing that generative training without image labels can learn visual features useful for classification. Findings include a link between generative performance and feature quality, with intermediate-layer features often better for classification than the final layer; OpenAI reported leading results on some small datasets and up to 72% ImageNet linear-probe accuracy. The work mainly demonstrated that a general sequence model can learn across domains.

## Practical use

Provides an experimental reference for studying generative pre-training, feature-layer selection, and trade-offs between domain-structural priors and compute scale.

## Evidence and limitations

Training used only low-resolution images and was computationally expensive—iGPT-L required roughly 2,500 V100 GPU-days versus about 70 for MoCo—and ImageNet results still trailed SimCLR, so no practical advantage should be claimed on this basis.

[Source](https://openai.com/index/image-gpt)
