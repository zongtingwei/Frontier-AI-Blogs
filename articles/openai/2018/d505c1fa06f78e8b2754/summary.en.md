---
article_id: d505c1fa06f78e8b2754
source_content_hash: dd5b00bc86d21253adc105d5697064ba3d162d0068dd728ad4f01586f88ff963
source_summary_hash: fb36e4883dba61dd550e8492ea5426013c417f49d37ef6c1ffe771fda22c55c6
generated_at: '2026-11-13T10:51:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: using only first-order derivatives for the meta-learning updates.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 9d7d6674a2fc76f83cc6222f0739a2b049f8c3c38bf4eaa7a7ff690e0af256d4
---

# On first-order meta-learning algorithms

This work studies how to learn parameter initializations that are easy to fine-tune using only first-order derivatives, enabling rapid adaptation to unseen tasks from the same distribution. The analyzed family of algorithms includes first-order MAML, and it proposes Reptile: repeatedly sampling tasks, training the model, then moving the initialization toward the trained weights. The authors report results on few-shot classification benchmarks and provide theoretical analysis explaining how the algorithms work.

## Practical use

Useful for understanding meta-learning approaches that avoid second-order derivatives, and the basic idea of using within-task training outcomes to improve a shared initialization.

## Evidence and limitations

The abstract gives no specific benchmark scores, computational costs, or theoretical conditions. Tasks come from a fixed distribution, so claims of rapid adaptation to arbitrary out-of-distribution tasks cannot be made.

[Source](https://openai.com/index/on-first-order-meta-learning-algorithms)
