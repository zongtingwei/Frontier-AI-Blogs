---
article_id: 4cfcabd825e526996df4
source_content_hash: 662996ac94c28bb48599b7b69f92396384a3b9819497ebf36c4cb123760a814d
source_summary_hash: d7db13defa94ef116a0fe22a944209566d36f9af45b7429504f10ad362caf83c
generated_at: '2026-11-16T11:12:09+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: we describe three approaches for rigorously identifying and eliminating
  bugs in learned predictive models
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:09+00:00'
  input_hash: e3e687394e5e668100e9481fd9498b72e176e53f6ca20fbd89f423fa779088e0
---

# Identifying and Eliminating Bugs in Learned Predictive Models

The blog defines a deep-learning bug as behavior that deviates from an intended specification and presents three approaches: adversarial testing, robust training for specification consistency, and formal verification. Some seemingly robust models achieve essentially 0% adversarial accuracy under strong attacks; two RL adversarial-testing methods reduce failures that once took days to find, or might have remained hidden, to minutes, and reveal that 3D navigation agents with average human-level performance can still fail completely on simple mazes. Interval bound propagation lowers provable error rates on MNIST and CIFAR-10, while optimization- and duality-based verification uses cutting planes to tighten bounds.

## Practical use

It offers practical directions for high-stakes model evaluation beyond average random-test metrics: actively searching for rare failures, incorporating specification bounds into training, and formally guaranteeing output properties when bounds can be computed.

## Evidence and limitations

Testing can find counterexamples but cannot guarantee a specification for every input; the formal method is sound but incomplete and may fail to prove a true property when its bounds are insufficiently tight. Results concern specific models, tasks, and datasets of the time, while scalable verification of large modern networks and complex real-world specifications remained open problems.

[Source](https://deepmind.google/blog/identifying-and-eliminating-bugs-in-learned-predictive-models)
