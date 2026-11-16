# Perch 2.0: The Bittern Lesson for Bioacoustics

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/8eccd47d0301abb38a4713a8aa7d29dfd2ee63ba3a4d88a9e60d9c40b700149e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-01-06

This technical report describes Google DeepMind's bioacoustic pretraining model Perch 2.0. It was trained on ~1.54 million recordings across 14,795 classes from four labeled datasets (Xeno-Canto, iNaturalist, Tierstimmenarchiv, FSD50K), expanding from the previous bird-only version to multiple taxonomic groups (~1.37 million bird recordings plus amphibians, insects, mammals, and others). The model uses EfficientNet-B3 (~12M parameters) on log-mel spectrograms of 5-second 32kHz audio, with training objectives including species classification cross-entropy, self-distillation from a ProtoPNet prototype classifier teacher to a linear student, a source prediction (DIET) self-supervised auxiliary loss predicting which recording a window came from, plus a generalized mixup that blends two or more sources with multi-hot labels; hyperparameters were tuned with a two-stage Vizier search. Perch 2.0 achieved then state-of-the-art results on the BirdSet and BEANS benchmarks (e.g., BirdSet ROC-AUC ~0.908), and despite almost no marine training data outperformed specialized models like Surf Perch and Multispecies Whale on few-shot marine transfer tasks (0.977 on the DCLDE 2026 species task). The report also proposes a hypothesis for why fine-grained species classification is a robust pretraining task and shows that reducing label granularity consistently hurts transfer performance.

## Practical use

Provides the complete training recipe (data, architecture, losses, hyperparameter search) for a supervised bioacoustic pretraining model, with directly reusable self-distillation and source-prediction loss designs; its embeddings can be used in downstream acoustic monitoring workflows such as species classification, one-shot retrieval, and few-shot transfer.

## Evidence and limitations

Evaluation used BirdSet, BEANS, and linear/prototype probe protocols as of writing, without fine-tuning the embedding model; training data is bird-dominated with very little marine audio. The claim that supervised pretraining beats self-supervised is the authors' hypothesis based on current data scale, not a general proof.

[Source](https://arxiv.org/pdf/2508.04665)
