---
article_id: 23b7db5612d90fac44a9
source_content_hash: 9589eee7b6f804c4e2c0a7d862a462a28d6f54d036ca32b62b2d6c9892c9074e
source_summary_hash: 3c85bf0dfaa7ceb1987404e4d99a7fbac0b2674719f54c0da07f7b0a7471ea17
generated_at: '2026-11-16T12:47:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we propose a two-stage pretraining method that shows better performance
  than training from scratch
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:22+00:00'
  input_hash: 87a8072b0c2a468c03f469fd714e9e889d0a65dc5db85c3f6c27a3bc30010066
---

# Chinese CLIP: Contrastive Vision-Language Pretraining in Chinese

The blog presents the Chinese CLIP project, which addresses the performance drop of using English CLIP with machine translation for cross-modal retrieval. The team proposes a two-stage pretraining method: initialize the two towers with a pretrained vision encoder (ViT, ResNet, etc.) and Chinese RoBERTa, contrastively tune the language tower with the image encoder frozen, then unlock the vision encoder for joint contrastive tuning. Training used about 200 million image-text pairs (including the Chinese portion of LAION-5B, Wukong, and translated Visual Genome/MSCOCO), with five released variants from ResNet-50 to ViT-H/14. Chinese CLIP achieved the best results on all three retrieval datasets (MUGE, Flickr30K-CN, COCO-CN), with the largest gap over prior models on MUGE.

## Practical use

Useful for selecting models for Chinese cross-modal retrieval and for the two-stage method of adapting CLIP to a new language, supported by ablation results; code and checkpoints are open-sourced on GitHub.

## Evidence and limitations

Evaluation is limited to three retrieval datasets plus zero-shot classification on ELEVATER; the blog itself notes that Chinese CLIP's role as a vision foundation model still needs validation. Results reflect publicly available data and experiments at publication time.

[Source](https://qwenlm.github.io/blog/chinese-clip)
