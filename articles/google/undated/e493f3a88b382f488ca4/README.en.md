# ALOHA Unleashed: A Simple Recipe for Robot Dexterity

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f37b81b45acc5812327eef2afe4b2c81c15ac0d97b49759406edc1d365f5fd97.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

ALOHA Unleashed trains dexterous policies via imitation learning on the ALOHA 2 bimanual teleoperation platform. Over about 8 months, 35 non-researcher operators collected over 26,000 demonstrations across 5 real tasks on 10 robots in 2 buildings (plus 3 simulated tasks with over 2,000 episodes), training one Transformer encoder-decoder Diffusion Policy per task: 4 RGB views are encoded with ResNet50, and the diffusion denoiser outputs 50-step action chunks (~1 second) executed open-loop; the 217M-parameter Base model takes 0.043 seconds per full denoising pass on an RTX 4090. The 5 real tasks are shirt hanging, shoelace tying, robot finger replacement, gear insertion, and random kitchen stacking, with success rates over 20 trials of 75%/70% (ShirtEasy/ShirtMessy), 70%/40% (LaceEasy/LaceMessy), 75% (FingerReplace), 95%/75%/40% (GearInsert stages), and 95%/65%/25% (RandomKitchen stages). Ablations show diffusion loss clearly outperforms L1 regression (70% vs 25% on ShirtMessy), and moderate filtering by episode length improves low-data performance (30% to 55%). The model shows partial generalization to unseen shirts, unseen robots, and new environments, plus learned behaviors including retry after failure, relative gripper control, and mode switching.

## Practical use

Gives researchers a reusable imitation-learning recipe for dexterous manipulation: data collection protocols (publicly documented), model architecture and training hyperparameters, ablation findings on data quantity and quality, and the conditions favoring diffusion policies over ACT-style regression, useful for designing large-scale teleoperation data collection and policy training pipelines.

## Evidence and limitations

Results are self-reported: one model per task (not a single multi-task model), success rates based on only 20 real trials per task (50 in simulation), with GearInsert and RandomKitchen staged by task progress. Policies replan every 1 second, which the authors note may not suit highly reactive tasks; each task needs thousands of human demonstrations, making collection costly; out-of-distribution initial states (e.g., shirt flipped 180 degrees, tangled laces) generally fail, and generalization observations are anecdotal rather than systematically evaluated.

[Source](https://aloha-unleashed.github.io/assets/aloha_unleashed.pdf)
