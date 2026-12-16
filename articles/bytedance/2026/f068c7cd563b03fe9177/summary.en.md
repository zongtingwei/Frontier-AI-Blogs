---
article_id: f068c7cd563b03fe9177
source_content_hash: 1cea3682d87a9b8d767f753ed4113c704287ac0e6a63be2e1d0c5eb16f986aba
source_summary_hash: 16b9418932db1a4efca592980d419b13977995b32b6631ab58902988e25df08b
generated_at: '2026-12-16T04:24:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Video Depth Anything: Consistent Depth Estimation for Super-Long Videos'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:00+00:00'
  input_hash: 76cddcb3c5ae46bdf7bf6e1d68967f312d4f61c3e2820b7437f356a3a2a54487
---

# Video Depth Anything: Consistent Depth Estimation for Super-Long Videos

Video Depth Anything (VDA) builds on Depth Anything V2 by freezing its encoder and replacing the DPT head with a new spatiotemporal head (STH) containing temporal self-attention layers, trained with a temporal gradient matching (TGM) loss plus scale-shift-invariant loss, requiring no optical flow or camera pose priors. Training uses ~730K depth-annotated video frames (TartanAir, VKITTI, PointOdyssey, IRS and other synthetic plus dual-target annotated data) and 620K unlabeled images via self-distillation; inference splits long videos into segments with keyframe references and overlap interpolation to avoid scale drift. On zero-shot video depth benchmarks (KITTI, Scannet, Bonn, NYUv2), VDA-L achieves SOTA geometric accuracy (δ1) on all four datasets and beats all compared methods on temporal consistency (TAE), with ~10% δ1 lead on KITTI, Scannet and Bonn; on an A100, VDA-L runs at 67ms per frame and VDA-S at 9.1ms (~30 FPS, real-time). The model handles videos of several minutes (e.g., 4690 frames), though accuracy on the short synthetic Sintel dataset falls short of DepthCrafter.

## Practical use

Shows a low-cost way to add temporal consistency to an image depth foundation model: frozen encoder plus spatiotemporal head, TGM loss replacing optical flow constraints, and keyframe referencing to suppress long-video scale drift, with full ablation data. Useful for robotics, AR/VR, and video editing scenarios needing temporally stable depth, point cloud generation, or 3D video conversion; the small model supports real-time inference.

## Evidence and limitations

Depth is affine-invariant relative depth (shared scale-shift across the whole video), not absolute metric depth. Training relies mainly on limited public video depth datasets, the backbone is not unfrozen for fine-tuning, Sintel short-sequence accuracy is below DepthCrafter (authors attribute this to lack of cinematic-focal-length training data), streaming video is not supported, and evaluated videos are at most 500 frames, with consistency on longer videos supported mainly by qualitative demos.

[Source](https://arxiv.org/pdf/2501.12375)
