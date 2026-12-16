# VideoWorld: Exploring Knowledge Learning from Unlabeled Videos

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/74aadabe364d6b57eb3eb8b589d13465d8bf25ccebf9589977f85d5bda3b5604.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-03-05

The report introduces VideoWorld, an autoregressive video generation model trained solely on unlabeled videos with next-token prediction, tested on Video-GoBench and robotic manipulation benchmarks (CALVIN, RLBench). The base framework combines a VQ-VAE (MAGVIT-v2 with FSQ quantization) and a Llama-architecture transformer. Two key findings emerge: video-only training can yield rule-learning, reasoning, and planning abilities, and compact representations of visual change are essential for knowledge learning. The proposed Latent Dynamics Model (LDM) compresses future H-step visual changes into latent codes, trained jointly with frame prediction. On Video-GoBench, a 300M-parameter VideoWorld reaches 5-dan level (Elo 2317 vs KataGo-5d 2253) without search or reward mechanisms; on CALVIN ABCD→D, video-only training nearly matches action-label oracle models (e.g., Push 56.2% vs 75.4%), and adding 30k trajectories raises Push to 72.7%. Ablations cover compression length, codebook size, and data source/quality, with UMAP visualizations and latent code interventions analyzing forward planning.

## Practical use

Useful for understanding a viable path to acquiring rule and planning capabilities from visual signals alone, the LDM compact-representation design and its ablation findings. Code, data, and the Video-GoBench benchmark are open-sourced, suiting researchers in video world models and unsupervised decision learning for reproduction and comparison.

## Evidence and limitations

Experiments are limited to simplified-visual Go and simulated robotics (CALVIN, RLBench); the report itself notes challenges in high-quality video generation and generalization to real-world settings. Robotic evaluation uses simulation success rates on 500 randomly sampled tasks, and the IDM still requires some action-labeled data; results reflect the model and data configurations at the time of the report.

[Source](https://arxiv.org/pdf/2501.09781)
