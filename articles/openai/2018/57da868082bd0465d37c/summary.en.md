---
article_id: 57da868082bd0465d37c
source_content_hash: 30dd56658a05ac58badafb87e683d5309c981a1ebfc58d3372884ea7fea1d7f2
source_summary_hash: aac4c68450dc1bf1ea0a24bfaf80d019f95b27c25f5cde0baaea0c3afca1a2c1
generated_at: '2026-11-13T10:51:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This metric, which we call mini-batch energy distance, combines optimal
  transport in primal form
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 1d276b75aef3a935d61b512dd8c059acf468ed052b9278c210c969b76c846cb1
---

# Improving GANs using optimal transport

The abstract introduces OT-GAN, which trains generative models by minimizing a 'mini-batch energy distance' between the generator and data distributions. This distance combines optimal transport in primal form with the energy distance in an adversarially learned feature space and provides unbiased mini-batch gradients. The authors report it is more stable during large-batch training and achieved state-of-the-art results at the time on several image generation benchmarks.

## Practical use

Provides methodological leads on distribution distances, gradient estimation, and training stability for generative models.

## Evidence and limitations

The page does not list specific datasets, evaluation metrics, or experimental numbers. The stability claim is tied to large-batch training conditions and cannot be extended to small-batch performance or computational efficiency.

[Source](https://openai.com/index/improving-gans-using-optimal-transport)
