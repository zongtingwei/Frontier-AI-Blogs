---
article_id: c66424114f15e0206d73
source_content_hash: bab468ff8c2f8df6632faa5ee8375378a3600f522582db172411e2e465b57fba
source_summary_hash: 8fc0af53545b55278ff5eed30ea872769e8748f5f3015004884b9f5eb9fb5c24
generated_at: '2026-12-19T06:55:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the Hunyuan3D-DiT for shape generation and the Hunyuan3D-Paint for
  texture synthesis
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:56:36+00:00'
  input_hash: ab89c9bcbc0b02a4a01010ccc730cf424fc0c5b9f5ff46bd33988194a8bdeed0
---

# Hunyuan3D 2.1: From Images to High-Fidelity 3D Assets with Production-Ready PBR Material

Tencent Hunyuan's technical report (also a tutorial) describes Hunyuan3D 2.1, a system for generating high-resolution textured 3D assets from a single image. It has two parts: Hunyuan3D-DiT, combining a flow-matching diffusion model with Hunyuan3D-ShapeVAE (mesh-surface importance sampling and variational token length) for shape generation, and Hunyuan3D-Paint, a mesh-conditioned multi-view diffusion model that produces albedo, metallic, and roughness maps per the Disney Principled BRDF, using spatially-aligned multi-attention, 3D-Aware RoPE, and a lighting-invariant training strategy for cross-view consistency and unlit albedo. Shape training used 100K+ meshes (from ShapeNet, ModelNet40, Thingi10K, Objaverse, etc.), texture training used 70K+ manually curated data filtered from Objaverse-XL, the texture model was initialized from Stable Diffusion 2.1's Zero-SNR checkpoint with AdamW at learning rate 5×10⁻⁵, requiring about 180 GPU-days. On benchmarks, Hunyuan3D-DiT outperformed Michelangelo, Trellis, TripoSG, Step1X-3D, and Direct3D-S2 on ULIP/Uni3D metrics (e.g., Uni3D-I 0.3213); Hunyuan3D-Paint beat SyncMVD-IPA, TexGen, and Hunyuan3D-2.0 with CLIP-FID 24.78 and CLIP-I 0.9207. The report fully discloses data processing, training strategy, and evaluation methods.

## Practical use

Serves as a practical tutorial for training or fine-tuning 3D generative models: readers can reproduce data preprocessing (normalization, watertight conversion, SDF/surface sampling, Hammersley-conditioned rendering), understand the two-stage architecture and training details, and follow the evaluation protocol (ULIP/Uni3D, FID/CLIP-FID/LPIPS) for comparisons. The staged design also supports generating textureless meshes alone or texturing custom assets.

## Evidence and limitations

The report covers the system version released in June 2025 and evaluations from that time; quantitative comparisons rely on automatic metrics and visual inspection, and evaluation-set construction (e.g., text prompts from a VLM) may introduce bias. No user studies or long-term validation in downstream applications are provided, and commercial models are compared anonymously as Model 1/Model 2 with limited details.

[Source](https://arxiv.org/pdf/2506.15442)
