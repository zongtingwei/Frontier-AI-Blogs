# HunyuanWorld-Mirror: Technical Report

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/fdaa4e7bdfb96c32f0fd4d849ba4fd233e592e0435255788ea953ec6b00d5929.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Tencent Hunyuan's WorldMirror (core of HunyuanWorld 1.1) is a unified feed-forward 3D reconstruction model: given multi-view images plus optional priors (camera poses, calibration intrinsics, depth maps), a single forward pass outputs point clouds/point maps, camera parameters, multi-view depth, surface normals, and 3D Gaussians (3DGS). The method introduces a multimodal prior prompting mechanism (pose and intrinsics encoded as a single token and concatenated; depth added as convolutional tokens to visual tokens), dynamic prior injection (priors randomly toggled on/off with 0.5 probability during training), and curriculum learning covering task ordering, data scheduling, and progressive resolution. On benchmarks, without priors, point-map reconstruction improves mean accuracy over VGGT and π³ by 10.4% and 17.8% on 7-Scenes and DTU; with all priors combined, 7-Scenes accuracy rises another 58.1%. Camera pose estimation achieves leading zero-shot results on RealEstate10K and TUM-dynamics; normal estimation (ScanNet/NYUv2/iBims-1) beats DSine, StableNormal, and others; novel view synthesis substantially outperforms AnySplat (RealEstate10K two-view PSNR 20.62 vs 17.62). Training used 15 datasets and 32 H20 GPUs over two stages totaling 150 epochs.

## Practical use

Shows how to fuse optional geometric priors in a feed-forward transformer while unifying multiple 3D prediction tasks; designs like single-token prior embedding, dynamic prior injection, normal blending supervision (ground truth plus depth-plane-fitted pseudo-labels), and a 3DGS gradient-consistency loss are directly reusable. Weights and code were publicly released on HuggingFace and GitHub at the time, usable for video/multi-view-to-3D scene reconstruction, novel view synthesis, and Poisson surface reconstruction from predicted normals.

## Evidence and limitations

Results are self-reported benchmark evaluations; performance is weak on dynamic or autonomous-driving scenes such as Sintel dynamic scenes and KITTI urban driving, which the authors attribute to insufficient such data in the training distribution. Input resolution is limited to 300–700 pixels, inputs with thousands of views are constrained on consumer GPUs, and the report includes no independent user replication.

[Source](https://3d-models.hunyuan.tencent.com/world/worldMirror1_0/HYWorld_Mirror_Tech_Report.pdf)
