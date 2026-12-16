---
article_id: 63b47b5a2ac101fd786d
source_content_hash: 3e4613abc5eb2fb360c76242b9f10d3ff77baa5e83482f74db05272c26eecde1
source_summary_hash: 42038935ee4a1aa3453ecad17c0252a06649533d6b372077f98835164ab7e601
generated_at: '2026-12-16T04:24:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'VideoWorld: Exploring Knowledge Learning from Unlabeled Videos'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:03+00:00'
  input_hash: 17813af1e99c71461b127b03588e28cb54aa975c1604b1475765e1162b0b78cf
---

# VideoWorld: Exploring Knowledge Learning from Unlabeled Videos

The report introduces VideoWorld, an autoregressive video generation model trained solely on unlabeled videos with next-token prediction, tested on Video-GoBench and robotic manipulation benchmarks (CALVIN, RLBench). The base framework combines a VQ-VAE (MAGVIT-v2 with FSQ quantization) and a Llama-architecture transformer. Two key findings emerge: video-only training can yield rule-learning, reasoning, and planning abilities, and compact representations of visual change are essential for knowledge learning. The proposed Latent Dynamics Model (LDM) compresses future H-step visual changes into latent codes, trained jointly with frame prediction. On Video-GoBench, a 300M-parameter VideoWorld reaches 5-dan level (Elo 2317 vs KataGo-5d 2253) without search or reward mechanisms; on CALVIN ABCD→D, video-only training nearly matches action-label oracle models (e.g., Push 56.2% vs 75.4%), and adding 30k trajectories raises Push to 72.7%. Ablations cover compression length, codebook size, and data source/quality, with UMAP visualizations and latent code interventions analyzing forward planning.

## Practical use

Useful for understanding a viable path to acquiring rule and planning capabilities from visual signals alone, the LDM compact-representation design and its ablation findings. Code, data, and the Video-GoBench benchmark are open-sourced, suiting researchers in video world models and unsupervised decision learning for reproduction and comparison.

## Evidence and limitations

Experiments are limited to simplified-visual Go and simulated robotics (CALVIN, RLBench); the report itself notes challenges in high-quality video generation and generalization to real-world settings. Robotic evaluation uses simulation success rates on 500 randomly sampled tasks, and the IDM still requires some action-labeled data; results reflect the model and data configurations at the time of the report.

[Source](https://arxiv.org/pdf/2501.09781)
