# 3DitScene: Editing Any Scene via Language-guided Disentangled Gaussian Splatting

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/7dd2a1616ebb15fff0aed12666fa2fdb5ba02e32cb5f44ecd2580d1145e728e8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-05-28

The 3DitScene framework lifts a single scene image into a 3D Gaussian splatting (3DGS) representation, first estimating depth with GeoWizARD and initializing Gaussians by duplicating pixels, then extending them to new views using Stable Diffusion inpainting and Score Distillation Sampling (SDS). It segments the scene with MobileSAM and distills OpenCLIP language features into the Gaussians' semantic embeddings to achieve object-level disentanglement, letting users select objects via text prompts or bounding boxes and perform translation, rotation, deletion, and restyling, as well as adjust viewpoints by specifying camera intrinsics and extrinsics. Compared with baselines such as AnyDoor, Object 3DIT, Image Sculpting, AdaMPI, and LucidDreamer, a 25-person user study showed 65.4% human preference for consistency and 64.0% for quality, with GPT-4v scores showing the same trend; ablations indicate layout augmentation improves optimization of occluded regions and the depth inpainting approach beats heuristic alignment.

## Practical use

Shows how to combine 2D generative priors (Stable Diffusion, SDS) with CLIP semantic distillation in an explicit 3D Gaussian representation for object-level editing and viewpoint control from a single image. The report includes complete training loss design, ablation evidence, and user study methodology, useful for implementation reference and baseline comparison of 3D-aware image editing methods.

## Evidence and limitations

Results rest on the authors' own 20-sample user study and qualitative comparisons, with each baseline evaluated in its own coordinate frame rather than a fully unified setup. The method depends on the quality of depth estimation, SAM, and CLIP models; the report gives no objective quantitative metrics and does not discuss failure cases or computational cost.

[Source](https://arxiv.org/pdf/2405.18424)
