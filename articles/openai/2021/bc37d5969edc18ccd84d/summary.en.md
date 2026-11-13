---
article_id: bc37d5969edc18ccd84d
source_content_hash: 3b09bd3474e7d0595e43a4ebf079eff3dfc1d321cb33061997b9123d28829618
source_summary_hash: e742bf2650449811d3996555a046441c19a8338c208b897648082ed7385249b5
generated_at: '2026-11-13T10:50:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We show that scaling a simple pre-training task is sufficient to achieve
  competitive zero-shot performance
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: ed877dde7afaeb05f1e2d9f4a9d3e202d9baae5457248351df1604d1f9c188a5
---

# CLIP: Connecting text and images

The article introduces CLIP, which uses contrastive learning on internet image-text pairs to build zero-shot image classifiers from natural-language class descriptions without task-specific retraining. The team evaluated transfer across 30+ datasets, reporting zero-shot ImageNet performance comparable to the original ResNet-50 and robustness gaps reduced by up to 75% on the datasets tested. It also notes that class wording and label sets affect both accuracy and bias.

## Practical use

Serves as a methodological reference for open-category image classification and cross-dataset evaluation, showing that zero-shot transfer, prompt design, and label-introduced bias should be examined together.

## Evidence and limitations

Counting, distance judgment, fine-grained classification, and out-of-distribution images remain weaknesses; benchmark results do not guarantee real-world deployment performance and do not eliminate privacy or surveillance risks.

[Source](https://openai.com/index/clip)
