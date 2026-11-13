---
article_id: 54f60ca8fca3578bca5c
source_content_hash: 0a0d9f0e287e41c26e0d8ddf8d2c60bf74234ad5befcff470e852b1d64a28198
source_summary_hash: bee481d84f12fc41d75aca0fec3a2df798578dc209a91a223b4ec7123ae6eee3
generated_at: '2026-11-13T10:56:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our implementation contains a number of modifications to the original
  model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 4ea9fdc8c400e71511aea4bccc00f6dea7dac3a46ed9ef951c0972d8ece1e41c
---

# PixelCNN++: Improving the PixelCNN with discretized logistic mixture likelihood and other modifications

The article introduces five changes in PixelCNN++: replacing the 256-way softmax over pixel values with a discretized logistic mixture likelihood, modeling whole pixels rather than RGB sub-pixels, adding downsampling, more shortcut connections, and dropout. The authors state these adjustments simplify the architecture and improve training and optimization through different mechanisms. The official report says the implementation achieved then state-of-the-art log-likelihood results on CIFAR-10, with implementation code linked.

## Practical use

Provides concrete directions for reproducing and improving autoregressive image generation models, including output distribution design, multi-scale structural modeling, and optimization adjustments.

## Evidence and limitations

The abstract gives no log-likelihood numbers, training speedup magnitudes, or individual contributions of each change; CIFAR-10 likelihood results are not equivalent to a comprehensive visual quality evaluation.

[Source](https://openai.com/index/pixelcnn-plus-plus)
