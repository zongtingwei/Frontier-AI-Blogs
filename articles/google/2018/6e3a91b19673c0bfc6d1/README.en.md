# Learning Sounding Objects from Unlabelled Video

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-08-06

The research jointly trained visual and audio networks from scratch using audio-visual correspondence (AVC), a binary classification task. AVE-Net aligned the two embedding types to learn semantics and support cross-modal retrieval, setting then-state-of-the-art results on two sound-classification benchmarks. AVOL-Net additionally used multiple-instance learning to compare an audio embedding with regional image descriptors, localising sounding objects without labels while processing frames independently, without motion information or temporal smoothing.

## Practical use

It provides self-supervised architectures for sound classification, image-to-audio or audio-to-image retrieval and sounding-object localisation using large collections of unlabelled videos.

## Evidence and limitations

The conclusions are limited to the audio-visual tasks and benchmarks in the papers; uses in reinforcement learning and other multimodal problems are potential directions without corresponding validation in the blog.

[Source](https://deepmind.google/blog/objects-that-sound)
