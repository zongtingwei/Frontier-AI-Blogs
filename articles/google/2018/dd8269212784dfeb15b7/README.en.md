# Neural scene representation and rendering: the Generative Query Network (GQN)

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-06-14

This blog introduces the Generative Query Network (GQN), published in Science, composed of a representation network that compresses an agent's observations of a scene into a vector and a generation network that 'imagines' the scene from previously unobserved viewpoints—trained entirely without human labels. Experiments showed GQN can generate sharp images without built-in perspective, occlusion, or lighting rules, learn to count, localize, and classify objects without object-level labels, and represent and reduce uncertainty; reinforcement learning agents using GQN's compact representations reached convergence-level performance with approximately 4 times fewer interactions than raw-pixel baselines.

## Practical use

Explains the design and experimental properties of a self-supervised scene representation and neural rendering framework, useful as a reference for label-efficient, multi-view scene understanding research.

## Evidence and limitations

Validated at the time only on procedurally generated synthetic 3D scenes; the blog explicitly notes many limitations compared to traditional computer vision, and the RL data-efficiency result comes from simulated environments.

[Source](https://deepmind.google/blog/neural-scene-representation-and-rendering)
