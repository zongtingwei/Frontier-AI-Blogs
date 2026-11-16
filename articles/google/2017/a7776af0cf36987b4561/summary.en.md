---
article_id: a7776af0cf36987b4561
source_content_hash: e747c7ba52863d82685fce710b86855a8d9d677d2fdb22fdd6d381fabd9603bf
source_summary_hash: efd85cb2c805a3a2ee7dc9189a0ce6230f8c5db5fdc2fa25016e2301f87bef87
generated_at: '2026-11-16T15:51:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Cognitive Psychology for Deep Neural Networks:'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: d9d0504d76e2b311beba6b1cfa06c3a6b0359326ac11afb4ae6ed76b670502a5
---

# Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

The paper applies hypothesis-driven behavioral probes from developmental psychology to deep neural networks, using children's shape bias in word learning as a case study. Two probe datasets were built: the CogPsyc data from Linda Smith (150 images, 50 triplets, controlled background and object size) and 90 real-world images from Google image search collected over about two days (30 triplets), each containing probe, shape-match, and colour-match images. For two one-shot classifiers trained on ImageNet—Inception Baseline (pretrained Inception features plus nearest neighbors, 87.6% one-shot accuracy) and Matching Networks (93.2%)—the shape bias Bs was 0.68 and 0.97 (CogPsyc/real-world) for IB and 0.7 and 1 for MN. Across 15 random seeds of Inception, bias varied notably (late-training mean 0.628, standard deviation 0.049 on CogPsyc) and fluctuated up to three standard deviations during training despite near-identical classification accuracy; MN inherited the bias of its input Inception model at the start of training and kept it. The paper proposes Matching Networks as a candidate computational-level model of human one-shot word learning.

## Practical use

Provides a reusable hypothesis-driven probing methodology and two probe dataset construction approaches for detecting hidden inductive biases in pretrained vision models. It warns practitioners reusing ImageNet pretrained models on color-critical tasks (e.g., fruit classification) about shape-bias risks, shows biases can propagate across composed modules, and suggests seed selection or early stopping as zeroth-order posterior model selection.

## Evidence and limitations

Behavioral probes reveal only computational-level preferences, not the neural mechanisms generating them. Results rest on specific architectures (Inception, Matching Networks) and ImageNet data, with bias magnitude partly reflecting ImageNet annotation statistics, so they may not generalize; the analogy of MN to human word learning is a computational-level proposal, and human-side predictions (e.g., individual differences in bias) were not experimentally verified.

[Source](https://arxiv.org/pdf/1706.08606)
