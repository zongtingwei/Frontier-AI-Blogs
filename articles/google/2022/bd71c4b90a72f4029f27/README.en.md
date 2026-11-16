# MuZero Applied to Bitrate Control for YouTube Video Compression

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-02-11

DeepMind and YouTube applied MuZero to the open-source VP9 codec libvpx. MuZero-RC replaced the default rate-control mechanism and selected the quantisation parameter QP frame by frame to reduce bitrate at similar quality. A self-competition mechanism compared current and historical performance, converting complex compression objectives into a WIN/LOSS signal to accommodate variation in video content and quality; after deployment on part of YouTube's live traffic, the official report states an average 4% bitrate reduction across a large, diverse video set.

## Practical use

It offers a practical example of reinforcement learning for sequential codec decisions, including generalization across videos, quality and bitrate constraints, and conversion of multiple objectives into an optimizable signal.

## Evidence and limitations

The findings come from an officially described preprint and partial live deployment, and 4% is an average for a particular video set. Only QP selection was replaced; the work does not show automatic handling of every encoding decision or generalization to other real-world systems.

[Source](https://deepmind.google/blog/muzeros-first-step-from-research-into-the-real-world)
