# DARLA: Improving Zero-Shot Transfer in Reinforcement Learning

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c5c28ee1672e6d59dd84cfacf33f07d64b59e26aba556c0435de206aa42f2ae7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes DARLA (DisentAngled Representation Learning Agent), a three-stage RL agent: first it learns disentangled representations of environment generating factors via unsupervised β-VAE training on unlabeled observations collected with a random policy (β-VAEDAE with denoising autoencoder feature space in DeepMind Lab; standard β-VAE in MuJoCo); then it learns a source-domain policy with a frozen vision module using DQN, A3C, or Episodic Control; finally it transfers zero-shot to the target domain. Evaluations cover DeepMind Lab seek-avoid tasks, Jaco robotic arm MuJoCo sim2sim, and sim2real reaching tasks. DARLA significantly outperforms entangled representations (DARLA_ENT), pure DAE (DARLA_DAE), UNREAL, and frozen/fine-tuned baselines on zero-shot transfer (Welch t-test p<0.01, N∈[60,150]), with a median improvement of 2.7x (elsewhere stated as 270.3%) across tasks and algorithms; degree of disentanglement correlates positively with zero-shot transfer performance (r=0.6, p<0.001). The report also notes that disentangled representations improve data efficiency on source tasks.

## Practical use

Serves as an empirical reference for using disentangled representation learning for RL domain adaptation (including sim2real): the report provides β-VAE vision module details, perceptual similarity loss, integration with each RL algorithm, network architectures, and hyperparameters (e.g., β=175 in MuJoCo), enabling reproduction or adoption of the three-stage pipeline in robot simulation transfer tasks.

## Evidence and limitations

Conclusions are limited to the specific environments (DeepMind Lab, MuJoCo/Jaco arm) and task settings used, and disentanglement evaluation partly relies on manual visual inspection heuristics. DARLA's asymptotic source-task performance is about 20% lower than baselines that can fine-tune their vision (fine-tuning the vision module under A3C significantly hurts transfer, while under DQN it performs better—unexplained by the report); the sim2real result is based on a single real robotic arm setup with one-time experiments, and need not generalize to other environments or algorithms.

[Source](https://arxiv.org/pdf/1707.08475)
