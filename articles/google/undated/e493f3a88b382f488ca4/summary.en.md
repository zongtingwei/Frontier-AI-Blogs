---
article_id: e493f3a88b382f488ca4
source_content_hash: 7215aacc55361445bcd9ea13e9c05efe4e06374ea984153071855ec4ff7c73db
source_summary_hash: fbc4e21be01be499a99d7da20f7b6c23ef7d786763ae3b71ab1054adce478385
generated_at: '2026-11-16T15:58:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we collect over 26k episodes for 5 real tasks, on 10 different robots
  in 2 different buildings
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:58:12+00:00'
  input_hash: 559aaa959b0dd459af4a994fdd239d7067f785c50767705aea3dc8250859dfb4
---

# ALOHA Unleashed: A Simple Recipe for Robot Dexterity

ALOHA Unleashed trains dexterous policies via imitation learning on the ALOHA 2 bimanual teleoperation platform. Over about 8 months, 35 non-researcher operators collected over 26,000 demonstrations across 5 real tasks on 10 robots in 2 buildings (plus 3 simulated tasks with over 2,000 episodes), training one Transformer encoder-decoder Diffusion Policy per task: 4 RGB views are encoded with ResNet50, and the diffusion denoiser outputs 50-step action chunks (~1 second) executed open-loop; the 217M-parameter Base model takes 0.043 seconds per full denoising pass on an RTX 4090. The 5 real tasks are shirt hanging, shoelace tying, robot finger replacement, gear insertion, and random kitchen stacking, with success rates over 20 trials of 75%/70% (ShirtEasy/ShirtMessy), 70%/40% (LaceEasy/LaceMessy), 75% (FingerReplace), 95%/75%/40% (GearInsert stages), and 95%/65%/25% (RandomKitchen stages). Ablations show diffusion loss clearly outperforms L1 regression (70% vs 25% on ShirtMessy), and moderate filtering by episode length improves low-data performance (30% to 55%). The model shows partial generalization to unseen shirts, unseen robots, and new environments, plus learned behaviors including retry after failure, relative gripper control, and mode switching.

## Practical use

Gives researchers a reusable imitation-learning recipe for dexterous manipulation: data collection protocols (publicly documented), model architecture and training hyperparameters, ablation findings on data quantity and quality, and the conditions favoring diffusion policies over ACT-style regression, useful for designing large-scale teleoperation data collection and policy training pipelines.

## Evidence and limitations

Results are self-reported: one model per task (not a single multi-task model), success rates based on only 20 real trials per task (50 in simulation), with GearInsert and RandomKitchen staged by task progress. Policies replan every 1 second, which the authors note may not suit highly reactive tasks; each task needs thousands of human demonstrations, making collection costly; out-of-distribution initial states (e.g., shirt flipped 180 degrees, tangled laces) generally fail, and generalization observations are anecdotal rather than systematically evaluated.

[Source](https://aloha-unleashed.github.io/assets/aloha_unleashed.pdf)
