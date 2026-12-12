# HunyuanWorld 1.0: Generating Immersive, Explorable, and Interactive 3D Worlds from Words or Pixels

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/f93ed723fa57e45e5455a1746099ca215f8ff5b548decd345f2b77cf251252e9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-08-13

Tencent Hunyuan's HunyuanWorld 1.0 is a framework that generates immersive, explorable, interactive 3D worlds from text or a single image. To address video methods' lack of 3D consistency and 3D methods' data scarcity and inefficient representations, it uses panoramas as a world proxy: a DiT-based Panorama-DiT generates a 360° panorama, a VLM-driven agentic process splits the scene into sky, background, and multiple foreground object layers, followed by cross-layer aligned depth estimation and layered mesh reconstruction, supporting mesh export, 3DGS representations, and long-range scene expansion via the Voyager video diffusion model. The team also built a panorama data pipeline with automatic filtering and human annotation, plus mesh compression (about 90% with Draco) and TensorRT inference acceleration, with applications in VR, physical simulation, and game development. Reported evaluations show it beats baselines like Diffusion360, MVDiffusion, and LayerPano3D on BRISQUE, NIQE, Q-Align, and CLIP-I/T metrics, e.g., text-to-panorama Q-Align of 4.4 and CLIP-T of 24.3.

## Practical use

Useful for understanding a complete panorama-proxy layered 3D world generation pipeline, including data cleaning, scene layering, depth alignment, and mesh export; its compatibility with existing graphics pipelines and object-level manipulation approach offers reference value for VR content production and game development, and it can serve as a comparison baseline for related research.

## Evidence and limitations

Evaluation relies mainly on CLIP similarity and no-reference image quality metrics, with no ground-truth comparison of 3D reconstruction geometric accuracy; long-range exploration depends on video diffusion extrapolation, which may introduce inconsistencies in unseen regions. Results are self-reported by the method authors, actual generation quality varies with scene type and style, and mesh reconstruction still requires completion in occluded areas.

[Source](https://arxiv.org/pdf/2507.21809)
