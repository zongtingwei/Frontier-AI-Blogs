---
article_id: 19b78ea11083222742b3
source_content_hash: fc237f7b78f1c8b52c9d021658fa2ff3a06df53bc4a7c15cd912e596381ccc3b
source_summary_hash: 55c2cd9cf9ed86b6642eccc2c670ab9037a50372d0b96c31693f5859ceec3861
generated_at: '2026-12-18T01:59:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: performance first improves, then gets worse, and then improves again
  with increasing model size, data size, or training time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:44+00:00'
  input_hash: e62252e101474c3032764313e40b941ba380a72627d0d1f9cea826c2b4ae9a2e
---

# Deep double descent

The blog describes the double descent phenomenon observed in CNNs, ResNets, and transformers: as model size, data amount, or training time increases, test error first falls, then rises, then falls again, with the peak occurring in the critical regime where the model just barely fits the training set. It presents three cases: model-wise double descent, sample non-monotonicity (at some intermediate model size, increasing training data to 4.5x actually hurts test performance), and epoch-wise double descent where training longer can reverse overfitting. Label noise amplifies the phenomenon, and SGD's implicit biases are thought to explain why well-performing models emerge in the overparameterized regime.

## Practical use

It helps explain why both 'bigger models are worse' and 'bigger models are better' are incomplete; when training large models, one can watch for test error peaks near the interpolation threshold, avoid letting early stopping or regularization mask the phenomenon, and explain cases where more data hurts.

## Evidence and limitations

The blog is an OpenAI research report consisting of experimental observations and preliminary intuitions; the authors state the mechanism is not fully understood and list it as an important open problem. The phenomenon is most pronounced without early stopping or regularization, and the sample non-monotonicity result is based on transformer experiments on a language translation task, not a universal conclusion.

[Source](https://openai.com/index/deep-double-descent)
