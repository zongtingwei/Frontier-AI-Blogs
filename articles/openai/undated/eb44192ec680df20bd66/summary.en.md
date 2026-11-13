---
article_id: eb44192ec680df20bd66
source_content_hash: eaa6e0f4cd9710a38842a034b56ce5d58a816a3edf8eb19ce99d8d27d97168ad
source_summary_hash: 33d9f24bb18ac43ed242c99bb5247f399f830e9109f396503313384f352132ac
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This provides an expression for computing the gradient which correctly
  accounts for the dependence
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: deaf1cda2a36965f3a20ffe30b7707e0661e0ef0b776c3cf4e35f16cb08aa22b
---

# Learning to Explore through Meta-Reinforcement Learning: Sampling Distributions and Post-Adaptation Returns

The report frames meta-reinforcement learning as learning to quickly obtain effective sampling distributions in new environments and proposes E-MAML, whose meta-gradient accounts for how initial trajectory sampling affects post-update returns; a second method, E-RL², retains exploration-stage information in the recurrent network's forward pass but excludes immediate exploration rewards from training-return calculations, evaluating early behavior through later gains. Experiments use Krazy World, with variable tile meanings and dynamics, and 20×20 mazes, evaluating on 32 training environments and 64 held-out test environments and averaging 64 repetitions of the complete experiment; at test time, gradient-based methods perform one policy update, while recurrent methods undergo three exploration episodes before evaluation on subsequent episodes. In Krazy World, E-MAML converges faster than MAML but reaches similar final performance, while E-RL² achieves the best final performance with higher early variance; recurrent methods perform better overall in mazes, and heuristic measures of tile coverage, repeated hazard encounters, and goal attainment support improved environment identification, although whether the extra gradient term actually corresponds to stronger exploration remains an open question.

## Practical use

The derivation helps researchers check whether meta-reinforcement-learning objectives omit sampling dependencies. The evaluation shows how pre- and post-adaptation returns, state coverage, and environment-identification measures can assess rapid adaptation beyond final reward alone.

## Evidence and limitations

Evidence is limited to two types of synthetic environments and does not establish transfer to real control tasks. Algorithms use different adaptation mechanisms and test-episode schedules, exploration metrics are heuristic proxies, and E-RL² is an extension inspired by E-MAML rather than an equally rigorous derivation.

[Source](https://arxiv.org/pdf/1803.01118)
