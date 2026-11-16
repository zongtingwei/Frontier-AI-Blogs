---
article_id: 173f36f149aec887d397
source_content_hash: a5212d49145f7803acf1a20ece04965ab4854c82362d27a3eb53932a27011678
source_summary_hash: e4a67f3bc05639dd714c95eec48b235a3a2b14540c85ee72efb8252cdc8c4549
generated_at: '2026-11-16T15:50:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: state-of-the-art few-shot density estimation on the Omniglot dataset.
  Furthermore, we visualize the learned attention policy
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: a42ac5fd1160fb18a32dac44917558c8be22f8ee0105c84d943e2434639d5310
---

# Few-shot Autoregressive Density Estimation: Towards Learning to Learn Distributions

This ICLR 2018 report extends PixelCNN to few-shot density estimation with two meta-learning methods. Attention PixelCNN encodes support-set images with shallow convolutions into patch key/value memories queried via additive attention at each pixel-generation step and concatenated with global context features; Meta PixelCNN applies MAML-style gradient adaptation with a learnable inner loss. In a diagnostic test, only Attention PixelCNN learned horizontal mirroring of 48×48 ImageNet images (0.90 nats/dim on validation vs. 2.65 baseline). On 26×26 binary Omniglot images, Attention PixelCNN achieved state-of-the-art NLL at 1/2/4/8-shot, 0.066 nats/dim at 4-shot (ConvDRAW 0.076), with Meta PixelCNN at 0.068; it has only 286K parameters and trains in under an hour for 10K steps. On Stanford Online Products, attention-generated samples better matched support-set textures (2.14 vs. 2.15 nats/dim validation), but showed no clear likelihood advantage.

## Practical use

Shows how to embed attention and gradient-based meta-learning into autoregressive generative models for few-shot density estimation. The Omniglot and natural-image experimental setups, NLL comparison tables, and attention visualizations serve as references for designing and evaluating few-shot generative modeling methods.

## Evidence and limitations

Results reflect the report's original experimental settings: Omniglot uses a 45-5 alphabet split, Stanford Online Products uses eBay product images, and the mirroring task retains minor errors at image edges. Attention brought no likelihood gains on natural images—the authors note likelihood-independent evaluation may be needed—and naively combining attention with meta-learning (Attention Meta PixelCNN, 0.069) did not beat attention alone.

[Source](https://arxiv.org/pdf/1710.10304)
