# Weakly Supervised Action Segmentation with Narration and Task Regularities

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-05-07

The work studies action segmentation without annotated action segments on CrossTask, a YouTube instructional-video dataset covering everyday tasks such as cooking and furniture assembly. Its flexible unsupervised model can optionally use two noisy weak-supervision sources: narration transcripts and structural regularities across videos. The blog reports substantial benefits from both sources for this model and prior models, even on top of rich features from state-of-the-art neural action and object classifiers, and finds that generative models of video features typically outperform discriminative models for segmentation.

## Practical use

Action segments support video cataloguing, search, and retrieval of relevant intervals, while the study offers guidance on combining language and task priors when precise annotations are costly or unavailable.

## Evidence and limitations

The evidence is limited to naturally occurring but noisy CrossTask instructional videos, and weak supervision does not provide exact action boundaries. No quantitative results are listed, and the typical advantage of generative models may not generalize to other video domains.

[Source](https://deepmind.google/blog/learning-to-segment-actions-from-observation-and-narration)
