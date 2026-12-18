---
article_id: 650ead310c3dba6f4ea3
source_content_hash: 274c4be0b91c881b28c33c74f5f985ae16ab137d54f82a2c70348c1e64d2dae6
source_summary_hash: 9c537bbd5ba2d69f68a61ee3327f348ace66cd28ef6b61eebe2f629040f478f1
generated_at: '2026-12-18T02:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Iterated amplification is a method for generating a training signal
  for the latter types of tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:53+00:00'
  input_hash: aa520f26b5ac4c3e4e321f496bd1b613cc0cf10547ed24f8a8a73b397e1e4475
---

# Learning complex goals with iterated amplification

OpenAI introduces iterated amplification, an AI safety technique that generates training signals without labeled data or reward functions. Humans demonstrate how to decompose a large task into smaller subtasks, and AI trained in previous iterations solves slightly larger tasks whose outputs serve as training signals, iteratively building a system capable of highly composite tasks. The assumption is that humans cannot directly perform or judge the whole task but can identify its components and complete small instances. Experiments on five toy algorithm tasks (e.g., shortest path, union find) showed performance comparable to direct supervised learning, despite using no real labels.

## Practical use

Offers an early method for building training signals from scratch for tasks beyond direct human evaluation; the post explains how it differs from expert iteration and debate and presents comparative experiments across five task types, useful for research on AI safety and indirect supervision.

## Evidence and limitations

The idea is at a very early stage: experiments are limited to simple toy algorithm domains, real humans were not used as training signals (planned for future work), and the goal was to match rather than exceed supervised learning performance. Effectiveness at superhuman-scale real tasks remains unverified.

[Source](https://openai.com/index/learning-complex-goals-with-iterated-amplification)
