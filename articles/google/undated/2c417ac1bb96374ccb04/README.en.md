# Open-Ended Learning Leads to Generally Capable Agents: DeepMind's XLand Environment and Open-Ended Training of Generally Capable Agents

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/26ec9a3be81af360b268f1a9fb3552b8be6716bebbdb3a09dc83eee0d00e7188.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

DeepMind's technical report introduces XLand, a vast and diverse space of tasks combining procedurally generated 3D physical worlds (topologies, objects, players, freeze/tag tools) with multiplayer games defined by DNF boolean predicates, covering competitive, cooperative, and mixed games. The training pipeline uses V-MPO-based deep RL with a GOAT goal-attention module exploiting Value Consistency, population-based training (PBT) to dynamically generate and filter tasks that are too easy or too hard, and generational training with policy distillation and expanding opponent pools. The fifth-generation agent achieves a 95% participation rate on the test set (100% on human-solvable tasks), 82% at the 10th percentile and 112% median normalized score, average return of 585 on a handcrafted task set (a lower bound of roughly 65% of optimal), and zero-shot generalization on holdout tasks like Hide and Seek, Capture the Flag, and Tag; ablations show removing dynamic task generation costs ~65% performance, removing GOAT ~30%, and removing PBT ~20%, and probe tasks reveal emergent tool use, trial-and-error experimentation, and option switching.

## Practical use

Useful for researchers in multi-task/multi-agent RL, automated curriculum learning, and open-ended learning: it provides reproducible dynamic task generation filtering criteria, a Nash-normalized percentile evaluation scheme, GOAT architecture details with ablation data, and XLand's task-space formalization methods (world topology graphs, Lipschitz analysis of game properties) for designing general agent training across large task spaces.

## Evidence and limitations

All results are confined to tasks within the XLand simulation environment and its held-out test sets, so they do not directly imply generalization to the real world or other domains; zero-shot failure cases (e.g., building multi-ramp structures, guiding followers) indicate missing tool-use and theory-of-mind capabilities, handcrafted task performance depends on threshold definitions, fine-tuning (~30 minutes/100M steps) was only validated on a few tasks, emergent-behavior interpretations are partly author hypotheses from value visualization, and the claim that agents do not perceive reward input rests on the architecture rather than independent verification.

[Source](https://arxiv.org/pdf/2107.12808)
