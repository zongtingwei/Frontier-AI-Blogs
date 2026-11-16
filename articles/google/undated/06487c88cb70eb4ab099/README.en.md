# Deep Reinforcement Learning from Human Preferences

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/4c2b5a0ff6f9cd6696d3e9c8263efbbe701123d4fa09f22bf28d6ef861b73a2a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes learning a reward function from pairwise human preferences over trajectory segments, then asynchronously optimizing it with policy gradient methods (A2C for Atari, TRPO for MuJoCo), using ensemble predictors and uncertainty sampling to select queries. On eight MuJoCo robotics tasks, 700 real human annotations nearly match RL trained on the true reward; on seven Atari games, 5,500 labels match or, in some games (e.g., Enduro due to human reward shaping), exceed RL. The report also demonstrates new behaviors with no definable reward function: training Hopper to do a continuous backflip with ~900 queries, Half-Cheetah to travel forward on one leg with 800 queries, and Enduro to keep pace with other cars with ~1,300 queries. Ablations show that training the reward predictor offline (not online) leads to anomalous behaviors exploiting flaws in the reward model, so human feedback must be interleaved continuously with RL training.

## Practical use

Useful for understanding the core RLHF pipeline design—trajectory-segment preference collection, Bradley-Terry reward model fitting, ensembling and regularization details, and query selection strategies—plus the full hyperparameters and outsourcing annotation guidelines in the paper's appendix, making it a solid engineering reference for learning reward functions from human preferences.

## Evidence and limitations

Results are based on simulated environments (MuJoCo robotics tasks and seven Atari games), with no real robots or real-world deployment. Real human feedback was collected in a single run (in MuJoCo, Reacher and Cheetah were labeled by the authors rather than external annotators), giving limited statistical strength versus synthetic feedback averaged over 3 or 5 runs; real human feedback failed to get past the first level in Qbert; and the Atari experiments masked the score display and removed life-loss and episode-end signals, so the setup differs from standard RL benchmarks.

[Source](https://arxiv.org/pdf/1706.03741)
