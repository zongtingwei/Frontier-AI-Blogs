---
article_id: 06487c88cb70eb4ab099
source_content_hash: 906c2cdfff83d652de40508e21529c95716ff7a95a48b7c7418514e321e24082
source_summary_hash: cf27db3ef440005f6dbf688fb062bfe6b0c80330bd1196c8a18aae68fb9ae20c
generated_at: '2026-11-16T15:52:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we need to communicate complex goals to these systems
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: 8d99dcb4d202414af1a52c8b2831f8eb3fa9516317dc490c8cb0a5d1b479e028
---

# Deep Reinforcement Learning from Human Preferences

The report proposes learning a reward function from pairwise human preferences over trajectory segments, then asynchronously optimizing it with policy gradient methods (A2C for Atari, TRPO for MuJoCo), using ensemble predictors and uncertainty sampling to select queries. On eight MuJoCo robotics tasks, 700 real human annotations nearly match RL trained on the true reward; on seven Atari games, 5,500 labels match or, in some games (e.g., Enduro due to human reward shaping), exceed RL. The report also demonstrates new behaviors with no definable reward function: training Hopper to do a continuous backflip with ~900 queries, Half-Cheetah to travel forward on one leg with 800 queries, and Enduro to keep pace with other cars with ~1,300 queries. Ablations show that training the reward predictor offline (not online) leads to anomalous behaviors exploiting flaws in the reward model, so human feedback must be interleaved continuously with RL training.

## Practical use

Useful for understanding the core RLHF pipeline design—trajectory-segment preference collection, Bradley-Terry reward model fitting, ensembling and regularization details, and query selection strategies—plus the full hyperparameters and outsourcing annotation guidelines in the paper's appendix, making it a solid engineering reference for learning reward functions from human preferences.

## Evidence and limitations

Results are based on simulated environments (MuJoCo robotics tasks and seven Atari games), with no real robots or real-world deployment. Real human feedback was collected in a single run (in MuJoCo, Reacher and Cheetah were labeled by the authors rather than external annotators), giving limited statistical strength versus synthetic feedback averaged over 3 or 5 runs; real human feedback failed to get past the first level in Qbert; and the Atari experiments masked the score display and removed life-loss and episode-end signals, so the setup differs from standard RL benchmarks.

[Source](https://arxiv.org/pdf/1706.03741)
