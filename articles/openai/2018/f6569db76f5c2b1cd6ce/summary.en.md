---
article_id: f6569db76f5c2b1cd6ce
source_content_hash: e1d11ef53f93e49f34c9d4b66cf83efc36b9acbfcc492ddfba6dcdb20ac23439
source_summary_hash: a525523f77f57b407f76ffc7a6a9a5a20ad2cf8f386cf3538589a2a948afbff5
generated_at: '2026-11-13T15:53:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: combination results in a highly discriminative metric with unbiased
  mini-batch gradients.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 1d4b446054d0b5d1d799b227894ffb42fa1a126d34ab4e909a37d47fc16925e6
---

# OT-GAN: Improving Image Generation with Optimal Transport and Minibatch Energy Distance

The report introduces OT-GAN, combining primal optimal transport with energy distance in an objective built from two independent real-data batches and two generated batches, with repulsion between generated batches correcting the gradient bias from directly using minibatch transport distances; transport costs are cosine distances in an adversarially learned feature space, Sinkhorn matching is not differentiated through, and the generator is updated more frequently than the discriminator. In an eight-Gaussian mixture task, the model retains coverage of all modes after the discriminator is fixed, while on CIFAR-10 it achieves an Inception score of 8.47±0.12 with a batch size of 8,000; random-matching and fixed pixel-space cost ablations score 4.64 and 4.93, respectively, supporting the roles of optimal matching and learned costs. Reported scores are 8.97±0.09 on an ImageNet dog subset and 3.84±0.05 for text-conditioned bird generation, but stability depends strongly on large batches, all experiments except the toy task use eight GPUs for several days, and statistical-consistency arguments require appropriate conditions on the cost function.

## Practical use

The work can inform research on batch bias, mode coverage, and optimal-transport matching in generative-model losses. Ablations of random matching, fixed costs, and batch size help identify both the sources of performance gains and their computational costs.

## Evidence and limitations

Results cover the reported image-generation benchmarks and the comparisons selected at the time, with Inception score as the main quantitative metric, so they do not establish improvement across every aspect of generation quality. Properties under a fixed discriminator require a nondegenerate cost function, small-batch training may remain unstable, and using the representations for other tasks receives only preliminary exploration.

[Source](https://arxiv.org/pdf/1803.05573)
