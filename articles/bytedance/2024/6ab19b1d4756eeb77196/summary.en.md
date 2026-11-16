---
article_id: 6ab19b1d4756eeb77196
source_content_hash: 44ec591fa8bdd09c3d23c913236b013ecc16a08c2269b085b8052f0e5c9c91a9
source_summary_hash: 61a696be1a421508897c8586fa29fffe5e29c45bd6670d2dfe3d34b17365bc1b
generated_at: '2026-11-16T15:49:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: FlowAR-H (1.9B parameters, FID 1.65), sets a new state-of-the-art
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: 5cb29d65920ed530e825a2aa67ab64d92d726334ded4a1a9a32447542a20da07
---

# FlowAR: Scale-wise Autoregressive Image Generation Meets Flow Matching

FlowAR improves VAR-style scale-wise autoregressive class-conditional image generation. It replaces VAR's fixed scale sequence {1,2,3,4,5,6,8,10,13,16} with a simplified {1,2,4,8,16} design and builds each scale's token map by directly downsampling the highest-resolution continuous VAE latent, making it compatible with any off-the-shelf VAE (DC-AE, SD-VAE, MAR-VAE). An autoregressive Transformer produces per-scale semantic conditions, and a per-scale flow matching model predicts velocity to transform noise into the target distribution, with Spatial-adaLN injecting semantics by position. On ImageNet-256, FlowAR-H (1.9B parameters) achieves FID 1.65 and FlowAR-L (589M) FID 1.90, surpassing VAR-d20 (2.95) and the larger VAR-d30 (1.97). Ablations show latent downsampling (FID 3.61) beats image downsampling (12.19), per-scale prediction beats per-token prediction, and Spatial-adaLN beats other semantic injection schemes.

## Practical use

Useful for understanding how to simplify scale-wise autoregressive architectures and decouple the tokenizer from the generator; its ablations (scale configuration, semantic injection, tokenizer compatibility) provide concrete design choices and data for building scale-wise generative models.

## Evidence and limitations

Evaluation is limited to ImageNet-256 class-conditional generation, with no text-to-image or higher-resolution results; FID metrics are automated ImageNet-benchmark evaluations. VAR results were measured with its official GitHub code and weights, and the report notes VAR's training details were not public at the time; conclusions under this training setup (400 epochs, batch 1024) and model scale do not necessarily transfer to other datasets or tasks.

[Source](https://arxiv.org/pdf/2412.15205)
