---
article_id: de1a91fe6feaf6e01df0
source_content_hash: bc93266b81d1af61a18f8455f8fb9d43110e2d9bdb029f9e03caca2394cd2a27
source_summary_hash: 3a6f5796ed9dec335a0eac839f000f6f349708252e4ddc034ef2c3e1516d9175
generated_at: '2026-11-16T13:02:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: OFASys, an AI framework targeting multimodal multitask learning
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:52+00:00'
  input_hash: 00a01bc9e782bd37225ea44fc5ef9861994641f2ddfd264c6269a03b6c110325
---

# OFASys: Enabling Multitask Learning with One Line of Code

OFASys uses an Instruction template to describe task inputs and outputs, parses it into task plans, and organizes multimodal training and inference through modality preprocessors, adapters, a universal computation model, and schedulers. An OFA+-based model covering text, images, speech, video, and motion data retained more than 95% of the specialist-model performance across 23 tasks and 7 modalities.

## Practical use

It can help quickly build multimodal multitask experiments while reducing engineering work for preprocessing, model assembly, batching, and device scheduling.

## Evidence and limitations

The over-95% figure is an aggregate blog report comparing OFA+ with specialist models, without per-task details; results depend on task plans, data, and training configuration.

[Source](https://qwenlm.github.io/blog/ofasys)
