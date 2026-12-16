# X-Dyna: Expressive Dynamic Human Image Animation

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/5b02d4b0d9ac1a976bb69d71074f4a4c10839c256956e390ed5aaaddf3d4ee01.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-01-20

X-Dyna is a zero-shot, single-image human animation pipeline built on diffusion models (SD 1.5 backbone with AnimateDiff as the temporal module) that reenacts a reference person's pose and expression from a driving video while generating natural motion for both person and background. Its core components are a lightweight Dynamics-Adapter that injects reference appearance via a shared-weight parallel UNet branch with trainable query projection and zero-initialized output projection residual self-attention (replacing ReferenceNet/IP-Adapter to avoid appearance constraints freezing the background), an S-Face ControlNet that learns identity-disentangled expression and head control implicitly from cross-identity face-swap patches without needing a face-swap network at inference, and a hybrid training strategy mixing portrait videos (~107,546 clips, 900 hours total, cropped to 896×512) with natural-scene videos (3,000 SkyScape sky timelapse clips). On the TikTok test set, X-Dyna reaches Face-Cos of 0.497 and Face-Det of 94.8%; on a self-built Pexels dynamic test set its DTFVD is 1.518, well below MagicAnimate (2.601), Animate-Anyone (2.310), MagicPose (2.412), and MimicMotion (3.590); 100 users rating 50 cases gave X-Dyna an overall score of 4.09 with ANOVA showing significant differences (all p ≤ 0.05). Ablations confirm that removing hybrid data training raises DTFVD to 1.652 and removing S-Face ControlNet drops Face-Cos to 0.442.

## Practical use

Useful for learning how to inject reference appearance into image-to-video diffusion models with a lightweight adapter without sacrificing dynamic generation; the Dynamics-Adapter design, cross-identity face-control training approach, and hybrid portrait/scene data strategy are directly relevant to controllable human animation and appearance-consistency research. The DTFVD and Face-Cos evaluation protocols are also reusable.

## Evidence and limitations

Results rest on the SD 1.5 backbone and self-reported evaluation: the TikTok test set has only static backgrounds, dynamic metrics rely on a self-built Pexels set (~100 clips of 2 seconds) with DTFVD using a pretrained DTDB backbone, and Animate-Anyone results come from an unofficial implementation. The report acknowledges imperfect appearance and identity preservation when target poses deviate greatly from the reference (e.g., extreme zooms), flawed hand-pose generation; code was open-sourced on GitHub at the time, but the report does not cover longer videos, higher resolutions, or extensions to later models.

[Source](https://arxiv.org/pdf/2501.10021)
