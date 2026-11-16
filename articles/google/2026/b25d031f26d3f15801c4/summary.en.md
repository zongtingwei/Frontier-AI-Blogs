---
article_id: b25d031f26d3f15801c4
source_content_hash: 94287f951d985ddac8fcbeee003f01348798f1a11751e3fd67bdc9beb3098f0f
source_summary_hash: 28b3746bfec0dab4531e0f4645cb2d95d46feba4fb50473d7d2458c8d7289221
generated_at: '2026-11-16T15:49:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It was trained in supervised fashion, providing both off-the-shelf
  classification scores for thousands of vocalizing species
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:50+00:00'
  input_hash: 470ba8f878f44785f9fb4bfe82ee722b7112faee8ae966df929925204438a0b3
---

# Perch 2.0: The Bittern Lesson for Bioacoustics

This technical report describes Google DeepMind's bioacoustic pretraining model Perch 2.0. It was trained on ~1.54 million recordings across 14,795 classes from four labeled datasets (Xeno-Canto, iNaturalist, Tierstimmenarchiv, FSD50K), expanding from the previous bird-only version to multiple taxonomic groups (~1.37 million bird recordings plus amphibians, insects, mammals, and others). The model uses EfficientNet-B3 (~12M parameters) on log-mel spectrograms of 5-second 32kHz audio, with training objectives including species classification cross-entropy, self-distillation from a ProtoPNet prototype classifier teacher to a linear student, a source prediction (DIET) self-supervised auxiliary loss predicting which recording a window came from, plus a generalized mixup that blends two or more sources with multi-hot labels; hyperparameters were tuned with a two-stage Vizier search. Perch 2.0 achieved then state-of-the-art results on the BirdSet and BEANS benchmarks (e.g., BirdSet ROC-AUC ~0.908), and despite almost no marine training data outperformed specialized models like Surf Perch and Multispecies Whale on few-shot marine transfer tasks (0.977 on the DCLDE 2026 species task). The report also proposes a hypothesis for why fine-grained species classification is a robust pretraining task and shows that reducing label granularity consistently hurts transfer performance.

## Practical use

Provides the complete training recipe (data, architecture, losses, hyperparameter search) for a supervised bioacoustic pretraining model, with directly reusable self-distillation and source-prediction loss designs; its embeddings can be used in downstream acoustic monitoring workflows such as species classification, one-shot retrieval, and few-shot transfer.

## Evidence and limitations

Evaluation used BirdSet, BEANS, and linear/prototype probe protocols as of writing, without fine-tuning the embedding model; training data is bird-dominated with very little marine audio. The claim that supervised pretraining beats self-supervised is the authors' hypothesis based on current data scale, not a general proof.

[Source](https://arxiv.org/pdf/2508.04665)
