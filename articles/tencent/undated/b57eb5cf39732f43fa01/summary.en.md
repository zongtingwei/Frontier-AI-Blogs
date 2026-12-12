---
article_id: b57eb5cf39732f43fa01
source_content_hash: 722cb6034f501fba9b01b954b6d42bfb46e11b467cff2a3b4f87af4da5a14163
source_summary_hash: 61bdc79728b24e24df6474dc335702f25e8855c9bdf539dd40dac0f110553bb8
generated_at: '2026-12-11T03:20:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: WorldMirror achieves state-of-the-art performance across diverse benchmarks
  from camera, point map, depth, and surface normal estimation to novel view synthesis
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:16+00:00'
  input_hash: 2e10f6b2c02f6eab5a2583271341aa7df6393e4f5852e6c206dc088d69b55079
---

# HunyuanWorld-Mirror: Technical Report

Tencent Hunyuan's WorldMirror (core of HunyuanWorld 1.1) is a unified feed-forward 3D reconstruction model: given multi-view images plus optional priors (camera poses, calibration intrinsics, depth maps), a single forward pass outputs point clouds/point maps, camera parameters, multi-view depth, surface normals, and 3D Gaussians (3DGS). The method introduces a multimodal prior prompting mechanism (pose and intrinsics encoded as a single token and concatenated; depth added as convolutional tokens to visual tokens), dynamic prior injection (priors randomly toggled on/off with 0.5 probability during training), and curriculum learning covering task ordering, data scheduling, and progressive resolution. On benchmarks, without priors, point-map reconstruction improves mean accuracy over VGGT and π³ by 10.4% and 17.8% on 7-Scenes and DTU; with all priors combined, 7-Scenes accuracy rises another 58.1%. Camera pose estimation achieves leading zero-shot results on RealEstate10K and TUM-dynamics; normal estimation (ScanNet/NYUv2/iBims-1) beats DSine, StableNormal, and others; novel view synthesis substantially outperforms AnySplat (RealEstate10K two-view PSNR 20.62 vs 17.62). Training used 15 datasets and 32 H20 GPUs over two stages totaling 150 epochs.

## Practical use

Shows how to fuse optional geometric priors in a feed-forward transformer while unifying multiple 3D prediction tasks; designs like single-token prior embedding, dynamic prior injection, normal blending supervision (ground truth plus depth-plane-fitted pseudo-labels), and a 3DGS gradient-consistency loss are directly reusable. Weights and code were publicly released on HuggingFace and GitHub at the time, usable for video/multi-view-to-3D scene reconstruction, novel view synthesis, and Poisson surface reconstruction from predicted normals.

## Evidence and limitations

Results are self-reported benchmark evaluations; performance is weak on dynamic or autonomous-driving scenes such as Sintel dynamic scenes and KITTI urban driving, which the authors attribute to insufficient such data in the training distribution. Input resolution is limited to 300–700 pixels, inputs with thousands of views are constrained on consumer GPUs, and the report includes no independent user replication.

[Source](https://3d-models.hunyuan.tencent.com/world/worldMirror1_0/HYWorld_Mirror_Tech_Report.pdf)
