---
article_id: cf1134280999fed071d2
source_content_hash: 9016946fb80e38bb4b68cde290b1777923f9381ca9d2b0d8d4d63def1768899d
source_summary_hash: ea770194c588103b10294afdab0c0fa4988ee40e119a4395e940a6265244a155
generated_at: '2026-11-13T10:50:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we wanted a way to measure how much our data filters were affecting
  the bias
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: cab0617e625fab99ec448021c2f9c19c5e740f3132b38b8334629555fa448c49
---

# DALL·E 2 pre-training mitigations

The article describes three data-level measures: filtering violent and sexual images, reweighting to mitigate bias introduced by filtering, and removing near-duplicate images to reduce training-image reproduction. GLIDE control experiments showed filtering reduced explicit content but could worsen gender bias; reweighting improved related proxy metrics. Deduplication removed nearly a quarter of the data, human evaluation slightly improved, and the model showed no reproduction in nearest-neighbor checks over 50,000 training prompts and their generated images.

## Practical use

Offers concrete methods for data governance in large-scale generative models and shows the interplay between safety filtering, distribution shift, and memorization that must be evaluated together.

## Evidence and limitations

Keyword frequency is only a bias proxy metric, and reweighting does not equal eliminating underlying bias; no reproduction found in limited testing does not guarantee memorization is fully eliminated, and filtering also removed many legitimate images.

[Source](https://openai.com/index/dall-e-2-pre-training-mitigations)
