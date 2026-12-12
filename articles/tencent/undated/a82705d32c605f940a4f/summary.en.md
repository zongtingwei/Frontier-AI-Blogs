---
article_id: a82705d32c605f940a4f
source_content_hash: 39fad07b9689ebf4bc9b2081eeb5afe71513a6695d9afaea21393657b64b250e
source_summary_hash: 025bef7905e5bceb2edf2171b0431c4fb1dad689a310f67a9d3a65a61f3d73dd
generated_at: '2026-12-11T03:20:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Taken together, HY-World 1.5 generates long-horizon streaming video
  at 24 FPS with superior consistency
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:15+00:00'
  input_hash: 1d52477e22d87654c282bac9f50ab635bafc898e8fdcff2cc3c766091d91c4f8
---

# HY-World 1.5: A Systematic Framework for Interactive World Modeling with Real-Time Latency and Geometric Consistency

Tencent Hunyuan's technical report introduces HY-World 1.5, centered on WorldPlay, a streaming video diffusion model that treats interactive world generation as next-chunk (16 frames per chunk) prediction, addressing the tension between real-time speed and long-term geometric consistency. Four design elements: dual action representation (discrete keyboard signals plus continuous camera poses injected via PRoPE), a reconstructed context memory combining temporal and spatial memory with temporal rewriting of positional encodings, WorldCompass RL post-training (clip-level rollouts, complementary action-following and visual-quality rewards, DiffusionNFT algorithm), and Context Forcing distillation aligning teacher-student memory contexts for 4-step denoising. Training used 320k videos (170k AAA game recordings, 60k DL3DV real 3D, 50k UE synthetic 4D, 40k Sekai real videos) with quality filtering and multimodal annotation. Inference uses 8-GPU sequence/attention hybrid parallelism, streaming progressive VAE decoding, and quantization to achieve 24 FPS long-horizon streaming generation. On 600 test cases, the full model outperforms CameraCtrl, SEVA, Gen3C, VMem, and Matrix-Game-2.0 on short-term (61-frame) and long-term (≥250-frame looped-trajectory revisit) PSNR, SSIM, LPIPS, and pose accuracy; human preference rates versus GameCraft, Matrix-Game-2.0, ViewCrafter, and Gen3C range 72.9%–92.1%, though it slightly trails the undistilled bidirectional teacher (48.1% vs 51.9%). It supports first- and third-person views, realistic and stylized scenes, and can combine with WorldMirror for 3D reconstruction, text-triggered dynamic events, and video continuation.

## Practical use

Useful as a complete technical roadmap for real-time interactive world models: action representation and memory design, RL post-training for world models, distillation of memory-aware models, and multi-GPU streaming inference engineering; the evaluation protocol (looped-trajectory revisit consistency) and baseline comparisons can serve as reference benchmarks for related research.

## Evidence and limitations

The report is Tencent's self-description, with main results based on its own 600 test cases and human evaluations and no stated third-party replication; ablation details point to separately published WorldPlay and WorldCompass papers not included. The 24 FPS performance depends on 8-GPU and quantization engineering configurations; long-term consistency is measured via generated-frame looped-trajectory comparisons, not real 3D reconstruction accuracy, and the 3D reconstruction application relies on the external WorldMirror pipeline.

[Source](https://3d-models.hunyuan.tencent.com/world/world1_5/HYWorld_1.5_Tech_Report.pdf)
