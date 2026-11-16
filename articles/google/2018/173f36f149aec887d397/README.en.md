# Few-shot Autoregressive Density Estimation: Towards Learning to Learn Distributions

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/53d7637fb5d41027c6ea0ce1d8566560255b9df0a960b59ed944c657ee4181e1.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-02-28

This ICLR 2018 report extends PixelCNN to few-shot density estimation with two meta-learning methods. Attention PixelCNN encodes support-set images with shallow convolutions into patch key/value memories queried via additive attention at each pixel-generation step and concatenated with global context features; Meta PixelCNN applies MAML-style gradient adaptation with a learnable inner loss. In a diagnostic test, only Attention PixelCNN learned horizontal mirroring of 48×48 ImageNet images (0.90 nats/dim on validation vs. 2.65 baseline). On 26×26 binary Omniglot images, Attention PixelCNN achieved state-of-the-art NLL at 1/2/4/8-shot, 0.066 nats/dim at 4-shot (ConvDRAW 0.076), with Meta PixelCNN at 0.068; it has only 286K parameters and trains in under an hour for 10K steps. On Stanford Online Products, attention-generated samples better matched support-set textures (2.14 vs. 2.15 nats/dim validation), but showed no clear likelihood advantage.

## Practical use

Shows how to embed attention and gradient-based meta-learning into autoregressive generative models for few-shot density estimation. The Omniglot and natural-image experimental setups, NLL comparison tables, and attention visualizations serve as references for designing and evaluating few-shot generative modeling methods.

## Evidence and limitations

Results reflect the report's original experimental settings: Omniglot uses a 45-5 alphabet split, Stanford Online Products uses eBay product images, and the mirroring task retains minor errors at image edges. Attention brought no likelihood gains on natural images—the authors note likelihood-independent evaluation may be needed—and naively combining attention with meta-learning (Attention Meta PixelCNN, 0.069) did not beat attention alone.

[Source](https://arxiv.org/pdf/1710.10304)
