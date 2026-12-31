---
article_id: af840c1ba75ea70e4c43
source_content_hash: 8e746c98cd68c5ce19e03cd11c8b4deca5904b9beb8b54cbd36a36bfad61bd8e
source_summary_hash: 4d7fa23509274cc42e6b764b340e2cef87399e8dcb6fb4b1b846401673788b1c
generated_at: '2026-12-31T05:26:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a neuron will contribute two unrelated concepts at once in about 1%
  or fewer of the cases
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:57+00:00'
  input_hash: cf88ece0f2a8669e9e90f3306530f5d012f55c24c9f292273d4f7198d8faa23c
---

# Returning to the neuron basis for interpretability, part 1: Answering three objections

The blog post answers three objections to studying language models at the neuron level by reading each MLP neuron's output vector via the J-lens (the tokens it promotes), and validating hypotheses with interventions such as ablation and cross-layer injection of output vectors. It finds that a single activation adds two unrelated concepts at once (type 3) in about 1% or fewer of cases, with 35 such neurons identified across four models (8B to 32B parameters); neuron output vectors keep roughly the same meaning across most layers, with conceptual changes over depth mostly due to later neurons adding new facets; and in Llama-3.1-8B-Instruct, tracing 18 facts, removing one fact typically required ablating 44 to 273 neurons, but deleting interpretable neurons related to the fact sufficed to change the answer.

## Practical use

It offers a practical method for interpreting single neurons using J-lens readouts, J-share classification, and intervention tests, useful for locating where facts are stored and for designing model editing and unlearning approaches—for example, it notes that editing methods targeting mid-layer subject tokens miss book-to-author facts.

## Evidence and limitations

Results cover only four models from 8B to 32B parameters with no scaling study; J-lens readout is only a proxy for interpretability with known weaknesses; intervention tests show neurons are necessary but not sufficient conditions. The work is mechanistic analysis with reference value and cannot be directly generalized to all models or tasks.

[Source](https://alignment.anthropic.com/2026/neuron-basis-theory)
