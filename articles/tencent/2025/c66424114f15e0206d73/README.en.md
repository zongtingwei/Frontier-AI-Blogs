# Hunyuan3D 2.1: From Images to High-Fidelity 3D Assets with Production-Ready PBR Material

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/f6142fe646f9ff22bacac95118ac952d382088a4c3fb7ccd0f1f8a5f8afd8a93.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-18

Tencent Hunyuan's tutorial-style technical report on Hunyuan3D 2.1, which generates high-resolution textured 3D assets from a single image. It has two components: Hunyuan3D-DiT, a flow-matching diffusion model built on Hunyuan3D-ShapeVAE (surface importance sampling, variational tokens) for geometry, and Hunyuan3D-Paint, a mesh-conditioned multi-view diffusion model producing albedo, metallic, and roughness PBR maps based on the Disney Principled BRDF, using spatially aligned multi-attention and 3D-Aware RoPE for cross-view consistency plus a lighting-invariant training strategy for shadow-free albedo. Training data includes 100k+ 3D assets (ShapeNet, Objaverse, etc.) for shape and 70k+ human-annotated items filtered from Objaverse-XL for texture, with preprocessing covering normalization, IGL watertighting, SDF sampling (~249,856 near-surface and ~249,856 uniform points), hybrid surface sampling (124,928 points per model), and 150-camera conditional renders via a Hammersley sequence. Benchmarks show Hunyuan3D-DiT beats Michelangelo, Trellis, and TripoSG on ULIP/Uni3D metrics (e.g., Uni3D-I 0.3213), and Hunyuan3D-Paint beats SyncMVD-IPA, TexGen, and Hunyuan3D-2.0 (CLIP-FID 24.78, LPIPS 0.1211); the texture model was initialized from a Stable Diffusion 2.1 Zero-SNR checkpoint and trained with roughly 180 GPU-days.

## Practical use

Serves as a complete reference for training or fine-tuning 3D generative models: data pipelines (watertighting, SDF/surface sampling parameters), DiT and VAE architecture details, losses, and training hyperparameters are all given concretely, and open-source code and weights enable single-image-to-3D pipelines for games, VR, and industrial design.

## Evidence and limitations

Evaluation relies on proxy metrics (ULIP/Uni3D point-cloud-text similarities, FID/LPIPS) and qualitative comparisons, with no user study details; commercial models (Model 1, Model 2) are only compared visually without disclosed performance numbers. Results are officially self-reported on mostly public-dataset objects, so generalization to real production settings needs user verification.

[Source](https://arxiv.org/pdf/2506.15442)
