# Dora: Sampling and Benchmarking for 3D Shape Variational Auto-Encoders

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/be98ebfb30ea3ee07ee4a7e8ba94a2bb6c87608f283b8737505221a4c8579dbd.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-03-24

Dora-VAE addresses detail loss in Vecset-based 3D shape VAEs caused by uniform point sampling by introducing Sharp Edge Sampling (SES), which detects edges with dihedral angles above a threshold (τ=30), samples their vertices and interpolated points, and merges them with uniform samples. A dual cross-attention (DCA) architecture encodes salient and uniform points separately before summing to produce latent codes; the model builds on 3DShape2VecSet and was trained on ~400k Objaverse meshes with 32 A100s for two days. The report also proposes Dora-bench, which stratifies GSO, ABO, Meta, and Objaverse test shapes into four detail tiers (~800 samples each) by salient-edge count and adds an SNE metric for normal-map reconstruction error in salient regions. With 1,280 latent codes, Dora-VAE beats XCube-VAE† and Craftsman-VAE on F-score, CD, and SNE across all tiers, approaching XCube-VAE with over 10,000 codes; ablations confirm both SES and DCA help. A 0.39B-parameter single-image-to-3D DiT diffusion model trained on Dora-VAE (32 A100s, three days) produces finer geometry than the same model trained on Craftsman-VAE†.

## Practical use

Shows how importance sampling improves detail reconstruction in Vecset-style 3D VAEs, offering a reference for compact-latent 3D generation pipelines; Dora-bench and the SNE metric can be reused to evaluate 3D VAEs across geometric complexity.

## Evidence and limitations

Conclusions rest on the authors' own Dora-bench and Objaverse training data, with evaluation limited to rigid object meshes—no textures or scenes. Quality degrades when compressing below 1,280 latent codes, and the image-to-3D comparison only covers the report's chosen baselines, as CLAY and Rodin Gen-1 could not be run.

[Source](https://arxiv.org/pdf/2412.17808)
