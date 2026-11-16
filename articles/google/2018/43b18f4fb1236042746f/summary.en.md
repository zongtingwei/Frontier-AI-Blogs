---
article_id: 43b18f4fb1236042746f
source_content_hash: 05d71709f8f8dce90db36de210391ffdbab6d5c1fb16e413a72562223d384cb7
source_summary_hash: 7c0ee5a0f354048e6423fded93daac1ba3ab2733d98bef7ce87826699a642f96
generated_at: '2026-11-16T11:12:52+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: He had already built a machine learning model to classify ramen
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:52+00:00'
  input_hash: 93ec74d938e8bf8dca39daa2eb6986264c06b71704157cce41044660fceb1992
---

# AutoML Vision Identifies Ramen by Shop

Data scientist Kenji Doi uploaded 48,000 labeled photos from Ramen Jiro locations to AutoML Vision to identify each bowl's source among 41 shops. Advanced mode trained automatically for about 24 hours and reached 94.5 percent accuracy; a faster, less accurate basic mode produced a model in about 18 minutes. The blog says automation can reduce architecture searches and tuning, while Doi hypothesized that subtle differences in meat cuts or topping arrangement may drive predictions.

## Practical use

The example supplies concrete image volume, training time, and accuracy figures for assessing the workflow and experimental cost of low-code, fine-grained image classification.

## Evidence and limitations

The result comes from one restaurant chain, without independent external testing or evidence of generalization across locations or time. The features used by the model remained unverified hypotheses, and 94.5 percent accuracy should not be extrapolated to other tasks.

[Source](https://blog.google/innovation-and-ai/products/noodle-machine-learning-can-identify-ramen-shop)
