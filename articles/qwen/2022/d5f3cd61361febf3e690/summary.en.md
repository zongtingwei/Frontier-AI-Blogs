---
article_id: d5f3cd61361febf3e690
source_content_hash: 3c0312d708be2d899db3443e8d315897bc3f8f97f58362049caa6f95d331e478
source_summary_hash: ac80c43dd4724deb03544a88306f38e22fbccf2c23644af797b77fe8858e791b
generated_at: '2026-12-16T04:25:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves 95 % of the performance with just 16 % of the parameters of
  task-finetuned models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:25:58+00:00'
  input_hash: a4a5d078981e8e1cd913564ef97a1ab30ac6476aab03a29889ba6af0f6373ee4
---

# OFASys Technical Report: A Multi-Modal Multi-Task Learning System and the OFA+ Generalist Models

Alibaba DAMO Academy released OFASys in December 2022, a multi-modal multi-task learning system whose core is a declarative "multi-modal instruction" interface that decouples task specification from model implementation: one instruction defines a task with multi-modal slots, and the system auto-generates training and inference plans. It provides 7 modality presets (TEXT, IMAGE, VIDEO, AUDIO, BOX, STRUCT, MOTION), 23 example tasks, support for CLM, S2S, and DDPM paradigms, and logical/physical two-layer schedulers for multi-task training. The OFA+ models trained with it first unify text, image, speech, video, and motion data in one model: OFA+ (Generalist) has 270M parameters trained jointly on 17 tasks without task-specific fine-tuning, while OFA+ (Generalist MoE) uses slot-wise sparse-activation MoE with 455M parameters and converges faster on video and audio tasks. Across 15 comparable tasks, OFA+ (Generalist MoE) reaches 95% of the average performance of task-fine-tuned specialist models using 16% of their parameters, and is reported to outperform Unified-IO (776M parameters) on some overlapping tasks.

## Practical use

Useful for understanding systematic training of multi-modal generalist models: the declarative instruction syntax and slot mechanism enable quickly defining cross-modal tasks; the layered components (preprocessors, adapters, backbone, losses, generators) and gradient-accumulation multi-task scheduling serve as design references for multi-modal multi-task frameworks; OFA+ per-task validation results offer a quantitative benchmark for joint multi-modal training effects.

## Evidence and limitations

Results are author-reported validation-set evaluations (VQA v2 on test-dev), with some tasks lacking validation sets and unreported scores; specialist and generalist models differ in parameter counts, so the report notes results are not strictly comparable. The Unified-IO comparison uses different task mixtures and scales and is not a controlled experiment; the text-to-motion task cannot be directly compared with existing benchmarks due to a switch to rotation parameter learning; the system was an in-progress preprint with U-Net structure and multi-modal in-context learning support unfinished.

[Source](https://arxiv.org/pdf/2212.04408)
