# ByteDance Seed Releases Seed3D 1.0: High-Fidelity 3D Models with Textures from Single Images

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-23

ByteDance's Seed team introduced Seed3D 1.0, a Diffusion Transformer-based 3D generation model that produces 3D assets end-to-end from a single image, with fine geometry, realistic textures, and PBR materials. It uses a VAE encoder plus DiT for geometry, an MMDiT multi-view model for texture consistency, and an estimation paradigm to decompose PBR materials from multi-view images. The company reports that its 1.5B-parameter geometry generation outperforms the 3B-parameter Hunyuan3D-2.1, that texture and material generation beat existing open- and closed-source models, and that it received the highest scores across dimensions in a human evaluation by 14 raters on 43 input images. The models can be imported into Isaac Sim for physics simulation and robot manipulation experiments, and scene layouts can be built with a VLM to extend from single objects to full 3D scenes.

## Practical use

Useful for understanding a technical pipeline for simulation-ready 3D asset generation from one image (geometry, multi-view texturing, PBR material modules) and for connecting generative models to Isaac Sim to build data and interactive environments for embodied AI training. The technical report and API are public, so developers can reference its three-stage data processing pipeline and evaluation methodology.

## Evidence and limitations

Performance claims come from official benchmarks and self-organized human evaluations whose sample size and baseline choices are set by the company, with no third-party replication. Robot manipulation experiments were conducted only in Isaac Sim simulation, with no real-world validation, and the company itself acknowledges that generation accuracy, generalization, and large-scale automated scene generation remain at an early exploratory stage.

[Source](https://seed.bytedance.com/en/blog/seed3d-1-0-released-generate-high-fidelity-3d-models-from-single-images-featuring-sota-texturing)
