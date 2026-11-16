# MbPA: Episodic-Memory-Based Local Parameter Adaptation for Neural Networks (ICLR 2018 Report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/52cdd78bcb464e536e9d3f269b1d5518589a92057fac77bccb22f228d7e40ce3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-02-28

This report covers Memory-based Parameter Adaptation (MbPA), published by a DeepMind team at ICLR 2018. MbPA augments a standard neural network with an episodic memory module (similar to a Differentiable Neural Dictionary) that stores embedding keys and label values during training; at test time it retrieves the K nearest neighbors of the current input and performs a local gradient update on the output-layer parameters, regularized by a Gaussian prior, then discards the updates afterward to avoid long-term overfitting. The report derives the update as maximum a posteriori (MAP) estimation and proves that attention-weighted prediction is a special case of MbPA fitting a constant function. Experiments cover three settings: (1) continual learning on Permuted MNIST with 20 sequential tasks, where MbPA beats an MLP baseline and outperforms EWC at most memory sizes except when storing only 100 examples, without needing task-boundary labels; (2) incremental ImageNet learning (ResNetV1, pretraining on half the classes then introducing all 1000), where MbPA learns new classes much faster than parametric and hybrid models—new-class top-1 accuracy of 46.2% at 0.1 epoch versus 16.2% for the parametric model, which catches up only after about 30 epochs—and remains ahead of both baselines after 20 epochs under imbalanced data (half the new classes with only a tenth of the data); (3) language modeling domain transfer, adapting the LSTM output softmax layer at test time on PTB and WikiText-2, reducing PTB test perplexity from 59.6 to 54.3 (LSTM+MbPA, a 5.3 improvement) and reaching 49.4 on WikiText-2 with LSTM+MbPA+cache (16.5 below baseline), with per-word-frequency buckets showing larger gains on low-frequency words.

## Practical use

Useful for readers working on continual learning, incremental learning, and test-time adaptation: the report provides reusable memory-augmented architecture details, hyperparameter settings (e.g., WikiText-2 optimum N=5000, K=256, T=1, α=0.15), the MAP derivation and the attention-equivalence proof as references for designing fast test-time adaptation mechanisms. The appendix's sensitivity analyses of memory size, neighbor count, and learning rate directly help reproduction.

## Evidence and limitations

Results reflect the experimental settings of the time: continual learning is limited to a small MLP with pixel embeddings on Permuted MNIST, incremental learning to ImageNet with ResNetV1, and language modeling to a single-layer LSTM on small test sets (PTB under 80,000 words) requiring extra L2 regularization against overfitting. The method runs multiple gradient steps per input at inference, adding computational cost; the report shows no reinforcement learning or other-domain results, performance varies with hyperparameters (memory size, neighbor count) and saturates beyond roughly 400k memories and 50 neighbors—bounds to keep in mind when borrowing the approach.

[Source](https://arxiv.org/pdf/1802.10542)
