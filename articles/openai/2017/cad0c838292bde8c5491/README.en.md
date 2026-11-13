# One-Shot Imitation Learning: Generalizing to New Tasks Through Attention

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/2096fc214d67c2aa4588124bc5d029e66d414313a585589304aab1df734a0027.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-12-04

The report proposes a one-shot imitation-learning framework that pairs two demonstrations of the same task during training and predicts actions from one demonstration and the current observation in the other; at test time, the policy receives one successful demonstration of a new task and attempts it under different initial conditions, using demonstration, context, and manipulation modules with temporal and inter-block attention for variable-length inputs and randomly dropping 95% of demonstration time steps to reduce computation. Block-stacking experiments include 140 training tasks and 43 test tasks involving 2–10 blocks, with 1000 scripted trajectories collected per training task and evaluation using unseen demonstrations across 100 configurations per task; the main results ensemble action distributions from 10 downsampled versions of a demonstration. Behavioral cloning trained on noisy trajectories performed similarly to DAGGER, and full trajectories generally outperformed final-state-only conditioning on more complex tasks—for example, DAGGER achieved 50.6% success on six-stage test tasks versus 35.9% with final-state conditioning—but on eight-stage tasks DAGGER and behavioral cloning reached only 18.0% and 24.0%, with most failures involving unrecoverable manipulation errors, leaving general robotic capability unestablished.

## Practical use

The work provides a reusable demonstration-pairing scheme, attention architecture for variable numbers of objects, and a generalization evaluation organized by task complexity for demonstration-conditioned policies. Comparisons among full trajectories, stage snapshots, and final states help assess whether intermediate information justifies its additional computational cost.

## Evidence and limitations

The main evidence uses structured block positions and gripper states as inputs, while image demonstrations and broader task distributions remain future work; one-shot refers to test-time conditioning, and training still requires many demonstrations. The snapshot baseline additionally receives stage boundaries, full trajectories are not best at every difficulty level, and single-stage evaluations in training curves do not establish generalization to complete tasks.

[Source](https://arxiv.org/pdf/1703.07326)
