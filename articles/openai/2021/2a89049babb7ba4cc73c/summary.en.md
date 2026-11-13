---
article_id: 2a89049babb7ba4cc73c
source_content_hash: 7e7e7b619285621d2dc8d86ee0e8bf4882f781888bd83c34ace894241778ed87
source_summary_hash: 29396d98e67c0fcd091358491bebc51107e3f583eba722f9c1229059b8632532
generated_at: '2026-11-13T15:28:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the sample from our model receives the majority vote for
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 99d160439279931eec348a037fa35ceb902b6ded065f14f7061243f0517894fb
---

# DALL-E Technical Report: Zero-Shot Text-to-Image Generation with an Autoregressive Transformer

DALL-E first uses a discrete variational autoencoder (dVAE) to compress a 256×256 RGB image into a 32×32 grid of image tokens, each selected from an 8,192-entry codebook, then concatenates up to 256 BPE text tokens and 1,024 image tokens into a single sequence whose joint distribution is modeled autoregressively by a 12B-parameter sparse decoder-only Transformer; training uses 250M internet-collected image–text pairs, including Conceptual Captions and a filtered YFCC100M subset, without MS-COCO annotations. In zero-shot evaluation, its MS-COCO FID is within approximately two points of the best prior method, and human evaluation with five votes per comparison judges its samples more realistic than DF-GAN's in 90.0% of cases and better matched to the text in 93.3%, after a pretrained contrastive model reranks 512 candidates. The report details engineering techniques including per-resblock gradient scaling for 16-bit mixed-precision training, PowerSGD gradient compression at approximately 85%, and parameter sharding, and observes emerging abilities in concept composition, text rendering, and preliminary zero-shot image-to-image translation.

## Practical use

The report describes the full training workflow and architecture of a large autoregressive text-to-image model, including three sparse attention-mask types and a logit-Laplace reconstruction distribution. Its practical guidance on preventing underflow in very large-scale 16-bit training informs replication, multimodal generative-model design, and distributed training.

## Evidence and limitations

Results reflect the model and evaluation settings around 2021: zero-shot advantages mainly appear on general distributions such as MS-COCO, whereas FID on specialized datasets such as CUB trails the best prior method by nearly 40 points. Qualitative abilities such as concept composition and image translation are illustrated through examples and described as inconsistent and only partly reliable; some training images overlap with the MS-COCO validation set, although the report's deduplication analysis finds no significant effect on results.

[Source](https://arxiv.org/pdf/2102.12092)
