---
article_id: 056a847a80e17ec37be6
source_content_hash: ca02f6dcce6f117d9ff72e28b9a88053c8481265e4deaca87cc61401e9708f0b
source_summary_hash: e5a7cb45ffafb512d4835a17aa53957b1b53b61205886c7fb91f086fb88bee13
generated_at: '2026-11-13T10:53:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: updating the initial parameters towards the final parameters learned
  on that task.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:58+00:00'
  input_hash: b4832367d9c0c3393f7eed9c877cd3f801d5ad405c6759af1ac14456ffe85730
---

# Reptile: A scalable meta-learning algorithm

The article introduces Reptile, a meta-learning algorithm that repeatedly samples tasks, performs multiple optimization steps on each, and shifts shared initial parameters toward the task-trained parameters, learning an initialization suited for few-shot adaptation. The algorithm requires neither unrolled optimization graphs nor second derivatives and is closely related to first-order MAML updates. The authors report performance comparable to MAML on Omniglot and Mini-ImageNet few-shot classification, with faster convergence due to lower update variance.

## Practical use

Offers a simple-to-implement few-shot learning baseline; with public implementations, one can study relationships between within-task update steps, gradient combinations, and initialization generalization.

## Evidence and limitations

Evidence comes mainly from the few-shot classification benchmarks and examples in the paper, and does not guarantee universal superiority over MAML across tasks. A single task update is equivalent to joint training and does not yield the meta-learning effects of multi-step updates described in the paper.

[Source](https://openai.com/index/reptile)
