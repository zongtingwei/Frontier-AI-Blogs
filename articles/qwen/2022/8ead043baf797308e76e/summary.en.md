---
article_id: 8ead043baf797308e76e
source_content_hash: 8c867995d0447ed44a000208fd6dc6e8ca439df53d08fa391ab66c43992160f7
source_summary_hash: 7496b84ff8d76fc988376814479ecd172028529197eb7b5f325fa5241c792022
generated_at: '2026-11-16T13:02:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The multitask learning is the key innovation of OFA
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:51+00:00'
  input_hash: 26df33e130d4e7702e9c59fc90f159bb266a76b52fa964b1c71e39ff48affc01
---

# OFA: Toward Building a One-for-All Model

OFA unifies vision-language, vision, and language tasks in a Transformer encoder-decoder framework, discretizing images and bounding boxes into sequences and using task instructions for eight-task multitask pretraining. The blog reports competitive results on VQA, visual entailment, image captioning, visual grounding, language tasks, and image classification, with cases of transfer to unseen tasks and domains.

## Practical use

It can support research on unified multimodal modeling, instruction-driven multitask learning, cross-modal serialization, and compositional generalization; the post also lists open model sizes from 33M to 930M.

## Evidence and limitations

Results depend on public datasets, particular tasks, and model size; the reported SoTA or comparable performance reflects the blog's experiments and does not establish results on every dataset or real-world use case.

[Source](https://qwenlm.github.io/blog/ofa)
