---
article_id: 6d057546f0b1892a7318
source_content_hash: de35cd248fdd88e125d18bb4e0372928d2f49793539ced021013db3e57159c19
source_summary_hash: 2960c10ad0f846383245affc2a81ebf63dd7d69209ed7054043fcdcf376d2cdf
generated_at: '2026-11-16T11:12:04+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: NEVIS’22 is actually composed of 106 tasks extracted from publications
  randomly sampled from the
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:04+00:00'
  input_hash: 89bdcc23130d447df60e713c141fdc66088ec4b54292b9a9339f62548f3abae2
---

# NEVIS’22: A Continual Visual Learning Benchmark with 106 Tasks

NEVIS’22 organises data randomly sampled from publications at major computer-vision conferences over three decades into 106 chronologically ordered supervised classification tasks, with an evaluation protocol, initial baselines, and open-source code. It evaluates both error rate and computation measured in floating-point operations, testing whether models can reuse knowledge to learn later tasks more efficiently. Initial experiments indicate that transfer learning and carefully designed fine-tuning, particularly with large pretrained models, offer competitive accuracy-efficiency trade-offs.

## Practical use

It provides a reproducible environment with chronologically accumulating tasks for comparing knowledge transfer, downstream error, and computational cost in continual learning, supported by reusable baselines and code.

## Evidence and limitations

The benchmark covers only sampled visual-classification tasks, and its ordering reflects historical research interests rather than open-world continual learning. Floating-point operations are not equivalent to latency or energy use, and the fine-tuning findings from initial experiments cannot be generalised to every architecture or task.

[Source](https://deepmind.google/blog/benchmarking-the-next-generation-of-never-ending-learners)
