---
article_id: 9f11083efd0aaf9a299f
source_content_hash: 5c3c72c7438af4cf91e42f927bb288651e34bdd31cf252ad2f01c0ed148840d1
source_summary_hash: ab94344ed4682b89fcfcc02ecbb17ff16c264932a35b71dbb23c09751b8d3595
generated_at: '2026-11-13T10:52:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we address by eliminating Exponential Moving Average from the teacher
  consistency model.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:57+00:00'
  input_hash: 8d4e26f6d49ae00bf11f7946e6f615fdea9fcf5bbc469813390ba0dc9582edc3
---

# Improved techniques for training consistency models

The article studies consistency training that learns directly from data without distillation, improving quality by removing the exponential moving average from the teacher consistency model, adopting the Pseudo-Huber loss, a log-normal noise schedule, and progressively doubling the number of discrete steps. The authors report one-step sampling FID of 2.51 on CIFAR-10 and 3.25 on ImageNet 64x64, and two-step FID of 2.24 and 2.77, surpassing distillation methods in the stated comparisons.

## Practical use

Offers concrete technical leads for reproducing and improving consistency training, especially for studying how teacher updates, loss functions, and noise schedules affect few-step generation quality.

## Evidence and limitations

Results come from author-reported experiments on image benchmarks; the overview does not provide the independent contribution of each change, full hyperparameters, or compute costs, so general superiority cannot be concluded.

[Source](https://openai.com/index/improved-techniques-for-training-consistency-models)
