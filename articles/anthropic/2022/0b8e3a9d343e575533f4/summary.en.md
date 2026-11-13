---
article_id: 0b8e3a9d343e575533f4
source_content_hash: ac2de92e918d2009567920afbd21c3bce106f27c524af8f4dd1a66734175f971
source_summary_hash: d9adff081ca78709c7007f62002825c0e6a773e8aff63a9a88721c49563aa07c
generated_at: '2026-11-13T10:53:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: as measured by randomized and blinded experiments. We then study our
  SoLU models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:00+00:00'
  input_hash: b6a8c4df8e8cb433fc2647a93e3761f082706a6cfc101ddfe2d0c12b75690653
---

# Softmax Linear Units

The research replaces the activation function with a Softmax Linear Unit (SoLU) and, via randomized and blinded experiments, finds a markedly higher fraction of MLP-layer neurons that correspond to human-understandable concepts, phrases, or categories on quick inspection, at little or no performance cost. The authors also report evidence supporting the superposition hypothesis: some features become more interpretable, possibly accompanied by other features being hidden and becoming harder to interpret.

## Practical use

A research reference for exploring how architecture choices affect neuron interpretability, and a reminder to inspect both visible features and hidden information.

## Evidence and limitations

More human-understandable neurons does not equal overall model transparency; the abstract retains cautious judgments about performance cost and feature-hiding mechanisms and provides no complete quantitative results.

[Source](https://www.anthropic.com/research/softmax-linear-units)
