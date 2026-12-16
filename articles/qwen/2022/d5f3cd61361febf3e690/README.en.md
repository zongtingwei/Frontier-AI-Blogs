# OFASys Technical Report: A Multi-Modal Multi-Task Learning System and the OFA+ Generalist Models

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/ef633bd961e5fc28b81a324847d28d7ba5e47df19622362dabaa022eb6ac17f6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-12-08

Alibaba DAMO Academy released OFASys in December 2022, a multi-modal multi-task learning system whose core is a declarative "multi-modal instruction" interface that decouples task specification from model implementation: one instruction defines a task with multi-modal slots, and the system auto-generates training and inference plans. It provides 7 modality presets (TEXT, IMAGE, VIDEO, AUDIO, BOX, STRUCT, MOTION), 23 example tasks, support for CLM, S2S, and DDPM paradigms, and logical/physical two-layer schedulers for multi-task training. The OFA+ models trained with it first unify text, image, speech, video, and motion data in one model: OFA+ (Generalist) has 270M parameters trained jointly on 17 tasks without task-specific fine-tuning, while OFA+ (Generalist MoE) uses slot-wise sparse-activation MoE with 455M parameters and converges faster on video and audio tasks. Across 15 comparable tasks, OFA+ (Generalist MoE) reaches 95% of the average performance of task-fine-tuned specialist models using 16% of their parameters, and is reported to outperform Unified-IO (776M parameters) on some overlapping tasks.

## Practical use

Useful for understanding systematic training of multi-modal generalist models: the declarative instruction syntax and slot mechanism enable quickly defining cross-modal tasks; the layered components (preprocessors, adapters, backbone, losses, generators) and gradient-accumulation multi-task scheduling serve as design references for multi-modal multi-task frameworks; OFA+ per-task validation results offer a quantitative benchmark for joint multi-modal training effects.

## Evidence and limitations

Results are author-reported validation-set evaluations (VQA v2 on test-dev), with some tasks lacking validation sets and unreported scores; specialist and generalist models differ in parameter counts, so the report notes results are not strictly comparable. The Unified-IO comparison uses different task mixtures and scales and is not a controlled experiment; the text-to-motion task cannot be directly compared with existing benchmarks due to a switch to rotation parameter learning; the system was an in-progress preprint with U-Net structure and multi-modal in-context learning support unfinished.

[Source](https://arxiv.org/pdf/2212.04408)
