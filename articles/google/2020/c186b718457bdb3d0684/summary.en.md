---
article_id: c186b718457bdb3d0684
source_content_hash: 5552155ce8a12c8139536880dacedf2bf148b832504eb240e00ac1095a6adfdc
source_summary_hash: 1ad2e193917b0275d846cd6b00bf5fea297a702ab9236018dc2c7f86d455dc19
generated_at: '2026-11-16T11:12:40+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Our model, and models from past work, both benefit substantially from
  both of these sources of supervision
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:40+00:00'
  input_hash: 49af163a4a82b3a241c6d8fb623c03f7354b88f8e0194b73cfe4764c7f2fb724
---

# Weakly Supervised Action Segmentation with Narration and Task Regularities

The work studies action segmentation without annotated action segments on CrossTask, a YouTube instructional-video dataset covering everyday tasks such as cooking and furniture assembly. Its flexible unsupervised model can optionally use two noisy weak-supervision sources: narration transcripts and structural regularities across videos. The blog reports substantial benefits from both sources for this model and prior models, even on top of rich features from state-of-the-art neural action and object classifiers, and finds that generative models of video features typically outperform discriminative models for segmentation.

## Practical use

Action segments support video cataloguing, search, and retrieval of relevant intervals, while the study offers guidance on combining language and task priors when precise annotations are costly or unavailable.

## Evidence and limitations

The evidence is limited to naturally occurring but noisy CrossTask instructional videos, and weak supervision does not provide exact action boundaries. No quantitative results are listed, and the typical advantage of generative models may not generalize to other video domains.

[Source](https://deepmind.google/blog/learning-to-segment-actions-from-observation-and-narration)
