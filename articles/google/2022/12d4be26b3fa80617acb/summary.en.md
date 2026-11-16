---
article_id: 12d4be26b3fa80617acb
source_content_hash: 9e7f40fe534ef3ad9426245113d47d2b3b166545f7a15775509e20ba98bd8b63
source_summary_hash: cf503d0726b3c0487a052e86a357de05ae8536fe195431fc173ac3d520ca637f
generated_at: '2026-11-16T15:50:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we identify a minimal sufficient "starter kit" of training ingredients
  required
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: f1dd009135fc8688d61a45b0a48c00599f12d17596b9353a5b01ef69e70ac3db
---

# Learning Robust Real-Time Cultural Transmission without Human Data

The report trains deep RL agents (MPO algorithm) in the 3D physics-simulated environment GoalCycle3D that perform zero-shot cultural transmission at test time: after observing expert demonstrations they immediately follow them, and can recall and reproduce demonstrated navigation paths even after the expert disappears mid-episode. Training uses no pre-collected human data. Through ablations, the report identifies a minimal component set MEDAL-ADR: memory (512-unit LSTM), expert coexistence, mid-episode expert dropout, an attention auxiliary loss toward other players (predicting relative positions, weight 10), and automatic domain randomization (ADR, which expands or contracts task parameter ranges between 0.75 and 0.85 thresholds based on a training cultural-transmission metric, covering 7 parameters such as world size, obstacle density, terrain ruggedness, and bot speed). Evaluation uses a CT metric computed from hold-out probe tasks and human-trajectory proxy experts; on an open 4-target task CT reaches 0.85, and across 1000 trials the agent's choices aligned with the demonstrated direction 100% of the time. Generalization analysis shows performance degrading as world size, obstacles, and terrain complexity exceed the training distribution; in a 6-target high-intersection task the agent can still follow but struggles to memorize. Neural activation analysis finds 'social neurons' encoding expert presence and 'goal neurons' activating upon entering goals.

## Practical use

Useful as a reference for studying social learning and imitation emerging from purely environmental reward: the CT metric design, two-option paradigm transfer, MEDAL-ADR component ablation method, and 'Goldilocks zone' curriculum idea are all reusable. The report also provides the training architecture (distributed framework, hyperparameter tables) and a limitations list, aiding reproduction or applying the same recipe to similar continuous-control tasks.

## Evidence and limitations

Training experts were near-perfect scripted bots, so the agent will follow and reproduce incorrect demonstrations (an objective misgeneralization case); human expert testing came from only one player on the team, preventing statistical inference about robustness across human populations. Tasks are limited to navigation with cyclic goals, episodes are short, with no fine motor control or irreversible events; the environment must support expert visibility, dropout, and procedural generation; evaluation does not distinguish whether the agent memorizes the geographic path or an abstract goal sequence. All results are limited to this simulated environment, and the report self-describes as reference value, not directly transferable to real robots or broader tasks.

[Source](https://arxiv.org/pdf/2203.00715)
