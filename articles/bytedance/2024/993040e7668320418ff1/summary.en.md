---
article_id: 993040e7668320418ff1
source_content_hash: 534d5a5b78e9b4a1cc5461198217deb39bc618708e6156055e7e5e6ee2a7e63f
source_summary_hash: 239f73c6ca866d06eddf563e57289dae8b7c2c0179bf026ff390369dc52f4898
generated_at: '2026-11-16T15:50:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we propose 3DitScene, a novel and unified
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: 80f8ef5765bd4e7c9bd1fefdc44cfa7dd5cde4495238a3068185e0dbeae82af5
---

# 3DitScene: Editing Any Scene via Language-guided Disentangled Gaussian Splatting

The 3DitScene framework lifts a single scene image into a 3D Gaussian splatting (3DGS) representation, first estimating depth with GeoWizARD and initializing Gaussians by duplicating pixels, then extending them to new views using Stable Diffusion inpainting and Score Distillation Sampling (SDS). It segments the scene with MobileSAM and distills OpenCLIP language features into the Gaussians' semantic embeddings to achieve object-level disentanglement, letting users select objects via text prompts or bounding boxes and perform translation, rotation, deletion, and restyling, as well as adjust viewpoints by specifying camera intrinsics and extrinsics. Compared with baselines such as AnyDoor, Object 3DIT, Image Sculpting, AdaMPI, and LucidDreamer, a 25-person user study showed 65.4% human preference for consistency and 64.0% for quality, with GPT-4v scores showing the same trend; ablations indicate layout augmentation improves optimization of occluded regions and the depth inpainting approach beats heuristic alignment.

## Practical use

Shows how to combine 2D generative priors (Stable Diffusion, SDS) with CLIP semantic distillation in an explicit 3D Gaussian representation for object-level editing and viewpoint control from a single image. The report includes complete training loss design, ablation evidence, and user study methodology, useful for implementation reference and baseline comparison of 3D-aware image editing methods.

## Evidence and limitations

Results rest on the authors' own 20-sample user study and qualitative comparisons, with each baseline evaluated in its own coordinate frame rather than a fully unified setup. The method depends on the quality of depth estimation, SAM, and CLIP models; the report gives no objective quantitative metrics and does not discuss failure cases or computational cost.

[Source](https://arxiv.org/pdf/2405.18424)
