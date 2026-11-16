---
article_id: b98bef9914392e12f875
source_content_hash: a2545a6e7f32cc458c038ad8ed157604a43c2df3ed58586692c8fcd24ab37164
source_summary_hash: 4c5800218ab23ee6a09aaa6a73f257b435dc04ef607b7f12163be48d5490c228
generated_at: '2026-11-16T15:51:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Automated Curriculum Learning for Neural Networks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 980d9168985695e1ab840f8c185ac2083d72e719a7fe98c2eae83fa349d79dab
---

# Automated Curriculum Learning for Neural Networks

This technical report (arXiv:1704.03003, Graves et al., Google DeepMind) proposes automated curriculum learning that uses a network's learning progress on each training sample as a reward signal for a non-stationary multi-armed bandit algorithm (Exp3.S) to decide stochastic curricula across tasks, removing the need for manually set task-difficulty thresholds. It defines two families of progress signals: loss-based prediction gains (PG, GPG, SPG, TPG, MPG) and newly proposed complexity gains grounded in the minimum description length principle (VCG, GVCG, L2G, GL2G), with bias analysis (e.g., PG contains a gradient variance term; SPG is unbiased but higher variance) and rewards adaptively scaled to [-1,1] via quantiles. Experiments on stacked LSTMs covered three curricula—character-level language modeling on n-gram-generated text, repeat copy (sequence lengths and repeat counts 1-13, 169 tasks), and 20 bAbI question-answering tasks (1M generated stories each)—each run with 10 random seeds, compared against fixed uniform sampling and direct training on target tasks. The method substantially accelerated learning, roughly halving the time to reach competent performance in some cases: in repeat copy, GVCG made variational-inference training reach targets about twice as fast as uniform sampling, with the policy first learning short sequences with high repeats before long sequences with low repeats, decoupling the two difficulty dimensions; on bAbI, PG beat uniform sampling in learning speed and tasks completed and discovered implicit orderings between tasks.

## Practical use

Provides reusable progress-signal definitions (with mathematical derivations and bias analysis) and a complete algorithm for designing automatic curriculum learning; it can guide gain selection in multi-task training (prediction gain for maximum-likelihood training, GVCG for variational inference) as a replacement for manually set task-promotion thresholds, and the bias analysis clarifies the bias-variance trade-offs among PG/GPG/SPG.

## Evidence and limitations

Results are limited to the report's three synthetic tasks (n-gram text, repeat copy, bAbI) and LSTM architectures, with no validation on real large-scale data or other models; the report itself notes uniform sampling was a surprisingly strong baseline, possibly due to implicit curriculum effects, and some signals underperformed (GPG and L2G worse than uniform on repeat copy; VCG poor on bAbI for unclear reasons); variational inference slowed overall bAbI training, and conclusions rest on 2017-era experimental settings.

[Source](https://arxiv.org/pdf/1704.03003)
