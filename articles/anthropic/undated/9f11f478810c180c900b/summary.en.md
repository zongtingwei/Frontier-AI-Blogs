---
article_id: 9f11f478810c180c900b
source_content_hash: 2b7fc486d7c6b697fefd2e7bdad65d5ea66bb8da330c59054554946e910adef7
source_summary_hash: bef62ec667081f044c6705c050f4bc7c35f0b72d8c5afa94d29952642e25db6f
generated_at: '2026-11-13T10:51:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The transcoder is memorizing something which the underlying model didn't.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 38c12b29f849ba6a2bc046a06d13d857aa2b75605a992bde77e8e7493a278a99
---

# A Toy Model of Mechanistic (Un)Faithfulness

Using a toy model computing absolute values, the article shows that a transcoder can learn a computational mechanism different from the original model even when accurately fitting its outputs. Repeated samples in training data and sparsity constraints can induce memorization features absent from the original model, so low reconstruction error does not guarantee mechanistic faithfulness. Preliminary experiments indicate that adding a Jacobian-matching loss can substantially mitigate this unfaithfulness, though the authors also discuss gradient masking and the possibility that feature superposition may make full matching inappropriate.

## Practical use

Provides research reference for evaluating sparse interpretation models: beyond output reconstruction error, one can examine local derivative structure, distinguish whether the true mechanism is recovered from whether the explanation is concise, and test for pseudo-mechanisms introduced by duplicate data.

## Evidence and limitations

The authors explicitly position this as a low-confidence preliminary research note. Evidence comes from simple toy models and does not show the method applies to real large models; the memorization metric is coarse, Jacobian matching can still be circumvented by gradient manipulation, and it is not an established optimal solution.

[Source](https://transformer-circuits.pub/2025/faithfulness-toy-model/index.html)
