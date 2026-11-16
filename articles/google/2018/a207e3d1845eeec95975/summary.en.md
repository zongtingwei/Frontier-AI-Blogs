---
article_id: a207e3d1845eeec95975
source_content_hash: 0ab496624f4ea624ebc5500ba0386d89836b893507c045558088da070bfc2cec
source_summary_hash: 1093ba3ef338676c7a9afb4346527c8bb0467e425eec628a3bf65e00b41224d6
generated_at: '2026-11-16T11:13:02+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Perspective scores comments based on their similarity to other comments
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:13:02+00:00'
  input_hash: 09cc6bb85ca7f899649247c8aa7fa473fc4445386b32e46b86feadfe19baa9ae
---

# Project Respect: Reducing AI Misclassification of LGBTIQ+ Identity Expression

The blog explains that the Perspective API scored comments by their similarity to comments marked as toxic, but insufficiently diverse training data could cause positive statements containing words such as "gay," "lesbian," or "transgender" to be classified as negative. Google therefore created Project Respect to collect diverse positive identity statements from LGBTIQ+ people and supporters for an open dataset. The site launched in March, and the project visited Pride events in Sydney, Auckland, and San Francisco with the aim of gathering globally representative data.

## Practical use

Developers could use diverse identity statements to train toxicity classifiers and test whether positive identity language is incorrectly associated with harassment.

## Evidence and limitations

The article describes an intended improvement rather than a demonstrated result: it provides no dataset size, evaluation metrics, or measured reduction in misclassification, and does not establish that Perspective's bias had been eliminated.

[Source](https://blog.google/innovation-and-ai/products/fairness-matters-promoting-pride-and-respect-ai)
