# RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ec66c1579baaada787820abf4ce99a9a59143b583ddcc6dfc4814623d1969831.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-12-22

RoboCat is a 1.18B-parameter visual goal-conditioned transformer decision model based on the Gato architecture with a frozen pretrained VQ-GAN encoder, trained on 240 tasks and fine-tuned on 13 tasks across 2 simulated and 3 real robot embodiments (Sawyer, Panda, KUKA 14-DoF) using 36 real robots, with tasks including stacking, tower/pyramid building, grasping, and gear/fruit insertion or removal. Tasks are specified by goal images, and the model adapts to new tasks, objects, and embodiments with only 100–1000 demonstrations — e.g., real Panda fruit-in-bowl insertion success of about 84% after fine-tuning on 500 demonstrations, and KUKA large-gear grasping improving from 56% (500 demos) to 86% (1000 demos). The report shows a self-improvement loop in which fine-tuned agents autonomously generate data (with a reward model for success detection and policy-pool auto-reset) that, when added to the next training round, boosts overall performance and adaptation efficiency, with positive cross-task transfer; RoboCat clearly outperforms 59 single-task visual foundation model baselines on most training and few-shot fine-tuned tasks.

## Practical use

Provides a training recipe for multi-embodiment generalist robot policies, covering visual goal conditioning with hindsight goal relabeling, the role of VQ-GAN tokenization and future-image token prediction, few-shot fine-tuning workflows, and success detection plus policy-pool reset for autonomous data collection — useful for designing multi-task robot learning systems and low-demonstration pipelines for introducing new skills.

## Evidence and limitations

Experiments are limited to controlled lab settings with low background visual diversity; the model uses only behavior cloning without online reinforcement learning, and task success is largely counted by human visual inspection (the reward model's ~90% accuracy is used only for data collection and reset). Simulation and real settings are not systematically aligned, zero-shot performance on a new embodiment (KUKA) is 0% so fine-tuning is required, and the model is stated to be research-only and not deployed in production.

[Source](https://arxiv.org/pdf/2306.11706)
