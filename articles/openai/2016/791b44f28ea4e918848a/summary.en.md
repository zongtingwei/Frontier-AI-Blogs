---
article_id: 791b44f28ea4e918848a
source_content_hash: ce7b3db2d699b9986289cbb7f5d737eb5aa8b9eaf165d90f7f37c32af0e0b590
source_summary_hash: 6dde7a5e638064d308025304611ebbc3204c30cc4a78f08ec4e58be053f79891
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Specifically, we train the generator to match the expected value of
  the
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 82540c2a852b36189eb557064d6661b21a55812bbe46d7d6841871b7e8853ef2
---

# Improving GAN Training: Semi-Supervised Classification, Image Generation, and Evaluation

To address unstable GAN training and the lack of a common evaluation method for generated samples, the report introduces matching mean features in intermediate discriminator layers, discrimination using within-batch sample similarities, historical parameter-averaging constraints, one-sided label smoothing, and virtual batch normalization using a fixed reference batch; adding a generated-sample class incorporates labeled, unlabeled, and generated data into semi-supervised classification. Different objectives benefit from different techniques: feature matching favors classification, with single-model test errors of 18.63±2.32% on CIFAR-10 with 4,000 labels and 8.11±1.3% on SVHN with 1,000 labels, whereas minibatch discrimination favors visual quality, with human real-versus-generated judgment accuracy of 52.4% on MNIST and 78.7% on CIFAR-10, although the authors themselves exceed 95% on the latter. The report also introduces the Inception score, balancing confident classifications of individual images with overall class diversity: evaluation on 50,000 samples gives 8.09±0.07 for the selected technique combination versus 11.24±0.12 for real data, ablations support some components' contributions, and 128×128 ImageNet samples exhibit recognizable animal features but incorrect anatomy, with no convergence guarantee for the method.

## Practical use

The report supplies concrete training components, a semi-supervised classification setup, and ablation comparisons for reproducing early GANs. It is particularly useful for studying why generation quality and classification performance require different objectives, and for combining human judgments with automated sample-quality metrics.

## Evidence and limitations

The findings are primarily empirical and limited to the reported datasets, architectures, and labeling configurations, while human judgments depend on participants' experience, motivation, and feedback. The Inception score is only a rough evaluation measure when kept separate from the training objective; directly optimizing it may produce adversarial examples, and it cannot establish that the generated distribution fully recovers the data distribution.

[Source](https://arxiv.org/pdf/1606.03498)
