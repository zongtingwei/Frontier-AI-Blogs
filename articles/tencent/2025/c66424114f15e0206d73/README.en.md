# Hunyuan3D 2.1: From Images to High-Fidelity 3D Assets with Production-Ready PBR Material

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/84270a4b1ff1c5f5827b7c42e4e3c2c6ca667dfbb0f708862ad34969c629f9ad.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-18

Tencent Hunyuan's technical report (also a tutorial) describes Hunyuan3D 2.1, a system for generating high-resolution textured 3D assets from a single image. It has two parts: Hunyuan3D-DiT, combining a flow-matching diffusion model with Hunyuan3D-ShapeVAE (mesh-surface importance sampling and variational token length) for shape generation, and Hunyuan3D-Paint, a mesh-conditioned multi-view diffusion model that produces albedo, metallic, and roughness maps per the Disney Principled BRDF, using spatially-aligned multi-attention, 3D-Aware RoPE, and a lighting-invariant training strategy for cross-view consistency and unlit albedo. Shape training used 100K+ meshes (from ShapeNet, ModelNet40, Thingi10K, Objaverse, etc.), texture training used 70K+ manually curated data filtered from Objaverse-XL, the texture model was initialized from Stable Diffusion 2.1's Zero-SNR checkpoint with AdamW at learning rate 5×10⁻⁵, requiring about 180 GPU-days. On benchmarks, Hunyuan3D-DiT outperformed Michelangelo, Trellis, TripoSG, Step1X-3D, and Direct3D-S2 on ULIP/Uni3D metrics (e.g., Uni3D-I 0.3213); Hunyuan3D-Paint beat SyncMVD-IPA, TexGen, and Hunyuan3D-2.0 with CLIP-FID 24.78 and CLIP-I 0.9207. The report fully discloses data processing, training strategy, and evaluation methods.

## Practical use

Serves as a practical tutorial for training or fine-tuning 3D generative models: readers can reproduce data preprocessing (normalization, watertight conversion, SDF/surface sampling, Hammersley-conditioned rendering), understand the two-stage architecture and training details, and follow the evaluation protocol (ULIP/Uni3D, FID/CLIP-FID/LPIPS) for comparisons. The staged design also supports generating textureless meshes alone or texturing custom assets.

## Evidence and limitations

The report covers the system version released in June 2025 and evaluations from that time; quantitative comparisons rely on automatic metrics and visual inspection, and evaluation-set construction (e.g., text prompts from a VLM) may introduce bias. No user studies or long-term validation in downstream applications are provided, and commercial models are compared anonymously as Model 1/Model 2 with limited details.

[Source](https://arxiv.org/pdf/2506.15442)
