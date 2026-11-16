# Progressive Neural Networks: continual learning and transfer via progressive columns

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d7f4f1c7175529862ceefb3add4767a83350f089592a68f0a088a383cc8d38b6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-10-22

Progressive Networks instantiate a new column per task, freezing old columns and using nonlinear lateral adapter connections to extract useful features from prior columns, preventing catastrophic forgetting by architecture. Evaluated with A3C across three RL domains: Pong variants, a random sequence of Atari games, and the 3D Labyrinth maze. Transfer scores: a two-column Pong network averaged 209% (vs. 100% single-column baseline and 181% full fine-tuning), Labyrinth reached 491%; on Atari, 8 of 12 target tasks showed positive transfer versus 5 of 12 for a pretrain-finetune baseline. The report also introduces average Fisher sensitivity (AFS) and perturbation analysis (APS) to localize where transfer occurs, finding it in both low-level perceptual and high-level control layers, with positive transfer at a balance between relying on source features and learning new ones. An appendix shows effective capacity utilization of new columns declines as columns grow, with quadratic parameter growth.

## Practical use

A classic reference for continual learning and multi-task RL: how column freezing plus lateral connections avoid forgetting, how Fisher sensitivity analysis locates where transfer happens, and engineering details for lateral adapters with dimensionality reduction.

## Evidence and limitations

It is a Google DeepMind research paper (arXiv:1606.04671); experiments are limited to A3C RL environments (Pong variants, Atari, Labyrinth). Parameters grow quadratically with task count, task labels must be known at inference to select columns, and the authors leave compression, pruning, and task identification to future work; conclusions reflect the experiments of that time, not current effectiveness in other settings.

[Source](https://arxiv.org/pdf/1606.04671)
