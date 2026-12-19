---
article_id: 056a847a80e17ec37be6
source_content_hash: 456e2605beac72bbb9baf9c5548504f68294d671195bc2ae5bfa98f2c4319760
source_summary_hash: 6a0e3428150c520d53bbbb288e7514e2ae9680eb584939c3fcf5b603c3232bc4
generated_at: '2026-12-19T06:35:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: repeatedly sampling a task, performing stochastic gradient descent
  on it, and updating the initial parameters towards the final parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:18+00:00'
  input_hash: 8fe4c6a03c53858fed2774129b2ecc39518daba34639fe0c21470582bd9b6162
---

# Reptile: A scalable meta-learning algorithm

The post introduces Reptile, a simple meta-learning algorithm that repeatedly samples tasks, runs stochastic gradient descent on each, and updates the initial parameters toward the final parameters learned on that task. Unlike MAML, it does not unroll the computation graph or compute second derivatives, only requiring black-box calls to optimizers like SGD or Adam, lowering compute and memory cost. Experiments show Reptile performs similarly to MAML on the Omniglot and Mini-ImageNet few-shot classification benchmarks and converges faster due to lower update variance.

## Practical use

Useful for understanding the principles of first-order meta-learning methods and their implementation differences. Official open-source code is available on GitHub: a TensorFlow implementation with Omniglot and Mini-ImageNet reproduction, plus a minimal PyTorch few-shot sine regression example for reproducing experiments or learning meta-learning programming.

## Evidence and limitations

Performance comparisons cover only the Omniglot and Mini-ImageNet few-shot classification benchmarks, not other tasks or larger datasets. The algorithm needs k>1 update steps to work—with k=1 it degenerates to joint training—and learns almost nothing on tasks where zero-shot learning is impossible. The blog's discussion of SGD generalization is presented as interpretive, and the description of Reptile's relation to first-order MAML was revised after reader feedback.

[Source](https://openai.com/index/reptile)
