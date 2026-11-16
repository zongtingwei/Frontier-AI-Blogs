# Chinese CLIP: Contrastive Vision-Language Pretraining in Chinese

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-24

The blog presents the Chinese CLIP project, which addresses the performance drop of using English CLIP with machine translation for cross-modal retrieval. The team proposes a two-stage pretraining method: initialize the two towers with a pretrained vision encoder (ViT, ResNet, etc.) and Chinese RoBERTa, contrastively tune the language tower with the image encoder frozen, then unlock the vision encoder for joint contrastive tuning. Training used about 200 million image-text pairs (including the Chinese portion of LAION-5B, Wukong, and translated Visual Genome/MSCOCO), with five released variants from ResNet-50 to ViT-H/14. Chinese CLIP achieved the best results on all three retrieval datasets (MUGE, Flickr30K-CN, COCO-CN), with the largest gap over prior models on MUGE.

## Practical use

Useful for selecting models for Chinese cross-modal retrieval and for the two-stage method of adapting CLIP to a new language, supported by ablation results; code and checkpoints are open-sourced on GitHub.

## Evidence and limitations

Evaluation is limited to three retrieval datasets plus zero-shot classification on ELEVATER; the blog itself notes that Chinese CLIP's role as a vision foundation model still needs validation. Results reflect publicly available data and experiments at publication time.

[Source](https://qwenlm.github.io/blog/chinese-clip)
