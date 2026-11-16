# RGB-Stacking: A Benchmark for Vision-Based Robotic Multi-Object Stacking

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-10-11

RGB-Stacking requires a robotic arm to stack a red object on a blue object within 20 seconds while a green object acts as an obstacle and distraction. Five object triplets with different geometries test grasping, flipping, balancing, and precise alignment. The pipeline has three stages: training a teacher with MPO from simulator states; training a vision policy using images, proprioception, domain randomization, and distillation; and improving it offline with real-robot data using CRR. For Skill Mastery, performance rose from 79% in simulation and 68% zero-shot on real robots to 82% after real-data improvement; Skill Generalisation reached 54% on real robots, while a hand-coded scripted baseline achieved 51%. The team also released a simulated environment, real-cell designs, 3D-printable object models, and robotics libraries.

## Practical use

Provides reproducible task divisions, a three-stage training pipeline, and physical-environment designs for research on multi-object manipulation, sim-to-real transfer, and offline policy improvement, while serving as a baseline for generalization to new objects.

## Evidence and limitations

Results are limited to the five test triplets and this experimental configuration. A substantial gap remains between mastery and generalization, and generalization to novel objects remains unsolved. The preprint and official results do not guarantee performance on other robots, objects, or real-world settings.

[Source](https://deepmind.google/blog/stacking-our-way-to-more-general-robots)
