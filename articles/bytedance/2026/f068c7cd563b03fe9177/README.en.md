# Video Depth Anything: Consistent Depth Estimation for Super-Long Videos

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/188e1aa3bc19506fa2069df3f3b30161b9aab9f67a4d020b3a8855d36642a5fb.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-10-14

Video Depth Anything (VDA) builds on Depth Anything V2 by freezing its encoder and replacing the DPT head with a new spatiotemporal head (STH) containing temporal self-attention layers, trained with a temporal gradient matching (TGM) loss plus scale-shift-invariant loss, requiring no optical flow or camera pose priors. Training uses ~730K depth-annotated video frames (TartanAir, VKITTI, PointOdyssey, IRS and other synthetic plus dual-target annotated data) and 620K unlabeled images via self-distillation; inference splits long videos into segments with keyframe references and overlap interpolation to avoid scale drift. On zero-shot video depth benchmarks (KITTI, Scannet, Bonn, NYUv2), VDA-L achieves SOTA geometric accuracy (δ1) on all four datasets and beats all compared methods on temporal consistency (TAE), with ~10% δ1 lead on KITTI, Scannet and Bonn; on an A100, VDA-L runs at 67ms per frame and VDA-S at 9.1ms (~30 FPS, real-time). The model handles videos of several minutes (e.g., 4690 frames), though accuracy on the short synthetic Sintel dataset falls short of DepthCrafter.

## Practical use

Shows a low-cost way to add temporal consistency to an image depth foundation model: frozen encoder plus spatiotemporal head, TGM loss replacing optical flow constraints, and keyframe referencing to suppress long-video scale drift, with full ablation data. Useful for robotics, AR/VR, and video editing scenarios needing temporally stable depth, point cloud generation, or 3D video conversion; the small model supports real-time inference.

## Evidence and limitations

Depth is affine-invariant relative depth (shared scale-shift across the whole video), not absolute metric depth. Training relies mainly on limited public video depth datasets, the backbone is not unfrozen for fine-tuning, Sintel short-sequence accuracy is below DepthCrafter (authors attribute this to lack of cinematic-focal-length training data), streaming video is not supported, and evaluated videos are at most 500 frames, with consistency on longer videos supported mainly by qualitative demos.

[Source](https://arxiv.org/pdf/2501.12375)
