---
article_id: 2c417ac1bb96374ccb04
source_content_hash: a88b9a0e3cb7292ad0fa3a90f6d1281a77c005a9a9d871d2145534148e945df0
source_summary_hash: f440bc3c5193e7c78a518927ec8eb067e7ce85f4a590fb1290d48ca857ea1c4e
generated_at: '2026-11-16T15:52:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we achieve consistent learning of new behaviours. The resulting agent
  is able to score reward in every one of our
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 2b8a073055c4ac9bccdcd6d24bea36d7090700730f50641b26a84d91f7d021d2
---

# Open-Ended Learning Leads to Generally Capable Agents: DeepMind's XLand Environment and Open-Ended Training of Generally Capable Agents

DeepMind's technical report introduces XLand, a vast and diverse space of tasks combining procedurally generated 3D physical worlds (topologies, objects, players, freeze/tag tools) with multiplayer games defined by DNF boolean predicates, covering competitive, cooperative, and mixed games. The training pipeline uses V-MPO-based deep RL with a GOAT goal-attention module exploiting Value Consistency, population-based training (PBT) to dynamically generate and filter tasks that are too easy or too hard, and generational training with policy distillation and expanding opponent pools. The fifth-generation agent achieves a 95% participation rate on the test set (100% on human-solvable tasks), 82% at the 10th percentile and 112% median normalized score, average return of 585 on a handcrafted task set (a lower bound of roughly 65% of optimal), and zero-shot generalization on holdout tasks like Hide and Seek, Capture the Flag, and Tag; ablations show removing dynamic task generation costs ~65% performance, removing GOAT ~30%, and removing PBT ~20%, and probe tasks reveal emergent tool use, trial-and-error experimentation, and option switching.

## Practical use

Useful for researchers in multi-task/multi-agent RL, automated curriculum learning, and open-ended learning: it provides reproducible dynamic task generation filtering criteria, a Nash-normalized percentile evaluation scheme, GOAT architecture details with ablation data, and XLand's task-space formalization methods (world topology graphs, Lipschitz analysis of game properties) for designing general agent training across large task spaces.

## Evidence and limitations

All results are confined to tasks within the XLand simulation environment and its held-out test sets, so they do not directly imply generalization to the real world or other domains; zero-shot failure cases (e.g., building multi-ramp structures, guiding followers) indicate missing tool-use and theory-of-mind capabilities, handcrafted task performance depends on threshold definitions, fine-tuning (~30 minutes/100M steps) was only validated on a few tasks, emergent-behavior interpretations are partly author hypotheses from value visualization, and the claim that agents do not perceive reward input rests on the architecture rather than independent verification.

[Source](https://arxiv.org/pdf/2107.12808)
