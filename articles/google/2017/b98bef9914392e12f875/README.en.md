# Automated Curriculum Learning for Neural Networks

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/eb558554d39f15a7c5d6d07924f36bca82235b66a2907670cef4f0a9c494f45b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-04-10

This technical report (arXiv:1704.03003, Graves et al., Google DeepMind) proposes automated curriculum learning that uses a network's learning progress on each training sample as a reward signal for a non-stationary multi-armed bandit algorithm (Exp3.S) to decide stochastic curricula across tasks, removing the need for manually set task-difficulty thresholds. It defines two families of progress signals: loss-based prediction gains (PG, GPG, SPG, TPG, MPG) and newly proposed complexity gains grounded in the minimum description length principle (VCG, GVCG, L2G, GL2G), with bias analysis (e.g., PG contains a gradient variance term; SPG is unbiased but higher variance) and rewards adaptively scaled to [-1,1] via quantiles. Experiments on stacked LSTMs covered three curricula—character-level language modeling on n-gram-generated text, repeat copy (sequence lengths and repeat counts 1-13, 169 tasks), and 20 bAbI question-answering tasks (1M generated stories each)—each run with 10 random seeds, compared against fixed uniform sampling and direct training on target tasks. The method substantially accelerated learning, roughly halving the time to reach competent performance in some cases: in repeat copy, GVCG made variational-inference training reach targets about twice as fast as uniform sampling, with the policy first learning short sequences with high repeats before long sequences with low repeats, decoupling the two difficulty dimensions; on bAbI, PG beat uniform sampling in learning speed and tasks completed and discovered implicit orderings between tasks.

## Practical use

Provides reusable progress-signal definitions (with mathematical derivations and bias analysis) and a complete algorithm for designing automatic curriculum learning; it can guide gain selection in multi-task training (prediction gain for maximum-likelihood training, GVCG for variational inference) as a replacement for manually set task-promotion thresholds, and the bias analysis clarifies the bias-variance trade-offs among PG/GPG/SPG.

## Evidence and limitations

Results are limited to the report's three synthetic tasks (n-gram text, repeat copy, bAbI) and LSTM architectures, with no validation on real large-scale data or other models; the report itself notes uniform sampling was a surprisingly strong baseline, possibly due to implicit curriculum effects, and some signals underperformed (GPG and L2G worse than uniform on repeat copy; VCG poor on bAbI for unclear reasons); variational inference slowed overall bAbI training, and conclusions rest on 2017-era experimental settings.

[Source](https://arxiv.org/pdf/1704.03003)
