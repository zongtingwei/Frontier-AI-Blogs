---
article_id: b9fb927a6e80930b2870
source_content_hash: e4943dd68b8f2804726f3440d545887490a03c5d5d980b14920b3174f0a689ba
source_summary_hash: 3c2ea53e51a7f2196d40aedc37047e81c2a28286b86a0c153f13c692a736e4ee
generated_at: '2026-11-16T11:05:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our networks have a strong bias towards object shape rather than colour
  or texture
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:41+00:00'
  input_hash: 37dc38274f8acf5c421d3ec95b4f1cfe51d3de2df915ffe2650e6bf192b1d029
---

# Interpreting deep neural networks using cognitive psychology: a shape bias case study

The blog introduces DeepMind's ICML-accepted paper using cognitive psychology experiments to study the 'black-box' problem of deep networks. The case study measured the 'shape bias' of Matching Networks and an Inception baseline on a one-shot word learning task: like human children, these networks strongly tended to match labels by object shape rather than colour or texture. The study also found the shape bias emerges gradually during early training, and that bias levels differ across random seeds, meaning networks with equal performance may rely on different inductive biases.

## Practical use

Demonstrates how classic cognitive psychology paradigms (such as shape bias measurement) can be borrowed to probe inductive biases inside neural networks, offering a reusable behavioural evaluation approach for interpretability research.

## Evidence and limitations

Conclusions are based on an image classification task and specific architectures; the blog stresses conclusions require a large sample of trained models, and no causal link is established between the shape bias and one-shot learning performance.

[Source](https://deepmind.google/blog/interpreting-deep-neural-networks-using-cognitive-psychology)
