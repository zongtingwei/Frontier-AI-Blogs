# CLIP Technical Report: Learning Transferable Visual Models from Natural Language Supervision

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/6478b6e571a7d6fcd846d8ef77bfd60c285f1986abb8f475eedc43de403074f5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-02-26

CLIP (Contrastive Language-Image Pre-training) jointly trains ResNet- or ViT-based image encoders and a Transformer text encoder with a contrastive objective that maximizes cosine similarity for correct pairs and minimizes it for incorrect pairs within each batch of N image–text pairs; using 400M internet-collected pairs in the WIT dataset, the report trains five ResNets and three ViTs from scratch for 32 epochs with a batch size of 32,768, with RN50x64 taking 18 days on 592 V100 GPUs and ViT-L/14 taking 12 days on 256 V100s. Evaluation across more than 30 datasets shows 76.2% zero-shot ImageNet top-1 accuracy, matching the original fully supervised ResNet-50 without using ImageNet's 1.28M training examples; under linear probing, the best model, ViT-L/14@336px, achieves then-state-of-the-art results on 21 of 27 datasets, while zero-shot CLIP substantially narrows the robustness gap of ImageNet models across seven natural distribution-shift datasets. Zero-shot performance remains weak on fine-grained classification, counting, and satellite-image classification, falls below a raw-pixel logistic-regression baseline on MNIST, and is estimated to require approximately 1,000 times more compute to reach state-of-the-art performance overall.

## Practical use

As the original technical account of image–text contrastive pretraining, the report explains CLIP's training methods, hyperparameters, zero-shot classification and prompt-engineering mechanisms, cross-dataset results, and analyses of data overlap, bias, and societal implications for surveillance. Its appendix dataset lists and linear-probe results provide reference benchmarks for replication and comparative experiments.

## Evidence and limitations

These are model evaluations from the report's publication period: zero-shot performance is near random on some tasks, and repeated tuning on full validation sets during development does not fully match a strict zero-shot setting; unfiltered internet pretraining data also impart social biases. Fairness and surveillance probes are preliminary and sensitive to class definitions and threshold choices, and comparisons between supervised and zero-shot learning do not establish clinical or real-world deployment outcomes.

[Source](https://arxiv.org/pdf/2103.00020)
