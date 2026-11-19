# Is Curiosity All You Need? On the Utility of Emergent Behaviours from Curious Exploration (SelMo Technical Report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/1f5ff59f5092c46163eaa757aa44c5f106aaf851cf66b86689d39ff92a97d9a5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-09-17

SelMo is an off-policy, curiosity-driven (forward-model prediction error as reward) self-motivated exploration method with two independent learning loops: a two-layer-MLP world model that annotates curiosity rewards via tanh-scaled prediction error, and an MPO policy optimized on FIFO replay. Experiments in two simulated continuous-control domains—9-DoF JACO arm manipulation (72-dim observations, red/blue cubes) and 20-DoF OP3 humanoid locomotion (49-dim observations), each trained 100K episodes with a single actor—show that curiosity alone sustainably elicits interpretable diverse behaviors (grasping, lifting, cube balancing, two-arm swinging gait, safe backward jump, safe sitting) that appear and vanish as the objective drifts. In downstream transfer on JACO's lift_red task, using 5 randomly selected SelMo policy snapshots (saved every 100 episodes) as fixed auxiliary skills within the RHPO hierarchical framework, snapshots from 10K–30K episodes (mid/late phase) yielded gains comparable to the SAC-X baseline with hand-designed auxiliary rewards.

## Practical use

Shows that beyond serving as task reward or pretraining, curiosity exploration's emergent behaviors can be retained via simple policy snapshots as auxiliary skills for downstream hierarchical RL; the off-policy curiosity implementation and snapshot-reuse baseline are reusable, and the appendix provides full state/action spaces and hyperparameters for both environments to aid reproduction.

## Evidence and limitations

All results are simulation-only (JACO and OP3), with no real-robot experiments; behavior emergence is partly assessed via visual observation and single-seed timelines; snapshots are randomly sampled from early/mid/late intervals, and automatic identification and retention of useful skills remains an open problem.

[Source](https://arxiv.org/pdf/2109.08603)
