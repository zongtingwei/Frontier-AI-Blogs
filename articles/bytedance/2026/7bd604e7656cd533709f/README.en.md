# Seed3D 2.0: Two-Stage Geometry, Unified PBR, and Part-Level Generation

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-23

Seed3D 2.0 uses a Coarse-to-Fine two-stage DiT to separate overall structure from detail generation and upgrades its VAE. A unified PBR model combines MMDiT, MoE, and VLM material priors to improve high-resolution textures and material decomposition. It also supports part segmentation and completion, articulated modeling, URDF output, and scene assembly. In an official blind evaluation, 60 experienced modelers compared six baselines across approximately 200 cases; Seed3D 2.0 led all geometry preference comparisons, while reported texture win rates against mainstream baselines started at 69.0%.

## Practical use

The article offers architectural references for 3D asset generation, physics simulation, and interactive scene design. At the time, readers could consult the technical report and access the Volcano Engine API through the stated path.

## Evidence and limitations

The SOTA claims, preference rates, and examples are official reports without independent reproduction in the post; the human evaluation has limited scale and test coverage. The official post cites remaining challenges in geometric detail and generalization, occlusion and mapping errors, inference efficiency, and real-world deployment.

[Source](https://seed.bytedance.com/en/blog/seed3d-2-0-released-higher-precision-and-greater-usability)
