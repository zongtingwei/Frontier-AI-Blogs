# OFA: Toward Building a One-for-All Model

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-11-14

OFA unifies vision-language, vision, and language tasks in a Transformer encoder-decoder framework, discretizing images and bounding boxes into sequences and using task instructions for eight-task multitask pretraining. The blog reports competitive results on VQA, visual entailment, image captioning, visual grounding, language tasks, and image classification, with cases of transfer to unseen tasks and domains.

## Practical use

It can support research on unified multimodal modeling, instruction-driven multitask learning, cross-modal serialization, and compositional generalization; the post also lists open model sizes from 33M to 930M.

## Evidence and limitations

Results depend on public datasets, particular tasks, and model size; the reported SoTA or comparable performance reflects the blog's experiments and does not establish results on every dataset or real-world use case.

[Source](https://qwenlm.github.io/blog/ofa)
