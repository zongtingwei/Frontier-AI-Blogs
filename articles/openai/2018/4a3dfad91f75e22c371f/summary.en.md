---
article_id: 4a3dfad91f75e22c371f
source_content_hash: 62bd9667760d890fa14940dea131c9506b003580799df89b1647a7ae0a1ba29d
source_summary_hash: 297a183b53f7749911795049c381271d1906d0066e2792f7c34bd80989afb3cc
generated_at: '2026-11-13T15:53:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We explore methods for option discovery based on variational inference
  and make
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 4a080e467ad7d55ecbdc6d1e5e4fee6d135ebd6ec5e7c6027266e7bab3a003f6
---

# Variational Skill Discovery: VALOR, Curriculum Learning, and Downstream Transfer Evaluation

The report connects variational skill discovery with variational autoencoders and introduces VALOR: a policy encodes random contexts into behavioral trajectories, while a bidirectional LSTM decoder recovers the context from state changes between 11 evenly spaced observations without reading actions, encouraging distinguishable dynamics; a curriculum gradually increases the number of contexts once decoding performance reaches a threshold. Using a common vanilla policy-gradient implementation, it compares VALOR, VIC, and DIAYN through displacement, rotation, and trajectory observations in simulated robots, with three random seeds for the core comparisons: context embeddings and curricula generally accelerate and stabilize training, locomotion performance is broadly similar across methods, and point-mass environments yield hundreds of decoder-distinguishable patterns, although curricula do not consistently expand behavioral diversity. A robotic hand produces some natural movements, but a high-dimensional humanoid does not discover natural gaits; in Ant-Maze, one selected, well-performing pretrained VALOR policy is frozen as the lower-level controller and outperforms a fixed random network, but performs similarly to hierarchical and nonhierarchical policies trained from scratch, providing no demonstrated downstream performance advantage from pretrained skills.

## Practical use

The work offers design ideas for skill pretraining without task rewards, including trajectory decoding, context embeddings, and gradual expansion of the skill count. It also helps distinguish training stability, decoding separability, behavioral diversity, and downstream task benefits as four separate evaluation objectives.

## Evidence and limitations

Evidence comes from simulation, with behavioral evaluation partly based on subjective observation; VIC and DIAYN use implementations that differ from their original papers, and Ant also receives a falling penalty. Additional distinguishable patterns may merely subdivide existing behaviors, and downstream experiments use only one selected pretrained policy, so they do not establish general transfer benefits.

[Source](https://arxiv.org/pdf/1807.10299)
