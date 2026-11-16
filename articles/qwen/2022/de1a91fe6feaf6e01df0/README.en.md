# OFASys: Enabling Multitask Learning with One Line of Code

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-28

OFASys uses an Instruction template to describe task inputs and outputs, parses it into task plans, and organizes multimodal training and inference through modality preprocessors, adapters, a universal computation model, and schedulers. An OFA+-based model covering text, images, speech, video, and motion data retained more than 95% of the specialist-model performance across 23 tasks and 7 modalities.

## Practical use

It can help quickly build multimodal multitask experiments while reducing engineering work for preprocessing, model assembly, batching, and device scheduling.

## Evidence and limitations

The over-95% figure is an aggregate blog report comparing OFA+ with specialist models, without per-task details; results depend on task plans, data, and training configuration.

[Source](https://qwenlm.github.io/blog/ofasys)
