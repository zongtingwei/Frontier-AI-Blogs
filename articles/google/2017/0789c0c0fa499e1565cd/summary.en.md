---
article_id: 0789c0c0fa499e1565cd
source_content_hash: 8be600379b2428d3b3e4324c43ac015a69fdffe50fadd34c34ce9f60c09a573b
source_summary_hash: b326c6deb85345ea70226091f2795d1cd0ab0d34b0d19bb9e6ce9f6edf4debf3
generated_at: '2026-11-16T11:05:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'the imagination-augmented agents outperform the imagination-less baselines
  considerably: they learn with less experience'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:40+00:00'
  input_hash: 9e962171f21709897c42b43967cc3393116c95e836e8463b39a23a813c0db542
---

# Agents that imagine and plan: imagination-based planning architectures

The blog introduces approaches from two DeepMind papers on imagination-based planning. Agents equipped with an 'imagination encoder' neural network learn to extract information from internal simulations useful for future decisions while ignoring irrelevant content, tolerating imperfect environment models, adapting the number of imagined trajectories, and learning different planning strategies. On Sokoban and a spaceship navigation task, imagination-augmented agents considerably outperform imagination-less baselines, solving tasks with fewer imagination steps.

## Practical use

Shows how to plan with learned internal simulations under imperfect models; the architectural designs (encoder, manager component, trade-offs among multiple models) serve as a reference for model-based RL research.

## Evidence and limitations

Experiments were only on simulated tasks such as Sokoban and spaceship navigation, with each level attempted once as part of the design; the blog acknowledges scalable rich model-based agents still require further research.

[Source](https://deepmind.google/blog/agents-that-imagine-and-plan)
