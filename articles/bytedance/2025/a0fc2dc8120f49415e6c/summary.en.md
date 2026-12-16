---
article_id: a0fc2dc8120f49415e6c
source_content_hash: 8e55253feb4c2ac4d675511f535c4937015fbd37b27df1b638b21eb092362d07
source_summary_hash: c3218b2e83fc5d197d5fd7ba5910bceb4e17494818a3c6611f958f506dfc1b24
generated_at: '2026-12-16T04:25:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'X-Dyna: Expressive Dynamic Human Image Animation'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:00+00:00'
  input_hash: eb69f511d05b0834c26724326d0ff32a83971b651ca674f53184b88b9fb0361e
---

# X-Dyna: Expressive Dynamic Human Image Animation

X-Dyna is a zero-shot, single-image human animation pipeline built on diffusion models (SD 1.5 backbone with AnimateDiff as the temporal module) that reenacts a reference person's pose and expression from a driving video while generating natural motion for both person and background. Its core components are a lightweight Dynamics-Adapter that injects reference appearance via a shared-weight parallel UNet branch with trainable query projection and zero-initialized output projection residual self-attention (replacing ReferenceNet/IP-Adapter to avoid appearance constraints freezing the background), an S-Face ControlNet that learns identity-disentangled expression and head control implicitly from cross-identity face-swap patches without needing a face-swap network at inference, and a hybrid training strategy mixing portrait videos (~107,546 clips, 900 hours total, cropped to 896×512) with natural-scene videos (3,000 SkyScape sky timelapse clips). On the TikTok test set, X-Dyna reaches Face-Cos of 0.497 and Face-Det of 94.8%; on a self-built Pexels dynamic test set its DTFVD is 1.518, well below MagicAnimate (2.601), Animate-Anyone (2.310), MagicPose (2.412), and MimicMotion (3.590); 100 users rating 50 cases gave X-Dyna an overall score of 4.09 with ANOVA showing significant differences (all p ≤ 0.05). Ablations confirm that removing hybrid data training raises DTFVD to 1.652 and removing S-Face ControlNet drops Face-Cos to 0.442.

## Practical use

Useful for learning how to inject reference appearance into image-to-video diffusion models with a lightweight adapter without sacrificing dynamic generation; the Dynamics-Adapter design, cross-identity face-control training approach, and hybrid portrait/scene data strategy are directly relevant to controllable human animation and appearance-consistency research. The DTFVD and Face-Cos evaluation protocols are also reusable.

## Evidence and limitations

Results rest on the SD 1.5 backbone and self-reported evaluation: the TikTok test set has only static backgrounds, dynamic metrics rely on a self-built Pexels set (~100 clips of 2 seconds) with DTFVD using a pretrained DTDB backbone, and Animate-Anyone results come from an unofficial implementation. The report acknowledges imperfect appearance and identity preservation when target poses deviate greatly from the reference (e.g., extreme zooms), flawed hand-pose generation; code was open-sourced on GitHub at the time, but the report does not cover longer videos, higher resolutions, or extensions to later models.

[Source](https://arxiv.org/pdf/2501.10021)
