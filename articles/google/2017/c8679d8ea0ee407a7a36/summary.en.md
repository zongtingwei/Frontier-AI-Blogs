---
article_id: c8679d8ea0ee407a7a36
source_content_hash: 5a430d0c4db1fbda802a14d5bef0e5c65c76234e502c9f5b2c3f07a44b356bfa
source_summary_hash: c8472aea8bc0d8001838e6a6eb30da71ca278f0cc62c6131ed583197488ba1ed
generated_at: '2026-11-16T11:12:19+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The library uses an object-oriented approach, similar to Torch/NN,
  allowing modules to be created which define
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:19+00:00'
  input_hash: ff838d552752b45e04f643d8f1ad01ed1faac7c923c90757e2ad2dd11ce13420
---

# DeepMind Open Sources Sonnet, a TensorFlow Neural Network Library

The blog announces the open sourcing of Sonnet, then a TensorFlow-based library using object-oriented modules and automatic variable reuse on subsequent calls to the same module. It supports submodules declared internally or supplied at construction, plus utilities for arbitrarily nested Tensor structures that simplify changing RNN state representations. Sonnet models can be mixed with raw TensorFlow and other high-level libraries. DeepMind notes that an earlier paper release contained a preliminary version and planned to synchronize the repository with its internal version.

## Practical use

It documents early high-level TensorFlow module design, particularly transparent variable sharing, hierarchical submodule reuse, and nested-Tensor utilities for organizing research code and modifying experiments.

## Evidence and limitations

This is a historical release within the TensorFlow ecosystem of that time, not a guarantee of current compatibility, maintenance, or availability. No benchmarks are provided, and the training-speed observation concerns DeepMind's broader move to TensorFlow.

[Source](https://deepmind.google/blog/open-sourcing-sonnet-a-new-library-for-constructing-neural-networks)
