---
article_id: 353747d8e480ef61fe88
source_content_hash: 4e413e128868fe2625e058b850434d49e648d4de5c7f70ac8e91969c855fb72e
source_summary_hash: eb3d2de164c46505389870637f87a8cd002a68e9830f576a8d5500bd7274b364
generated_at: '2026-11-16T15:50:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a framework for constructing novel RL algorithms that is specifically
  designed to enable agents
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T16:00:43+00:00'
  input_hash: f13df989e9a0167f4fd732fb427e785d27c052f502768bdd48c05bca2fe04896
---

# Acme: A Research Framework for Distributed Reinforcement Learning

This technical report (arXiv:2006.00979, second version), a collaboration between DeepMind and the Google Research Brain Team, describes the design of the Acme RL framework. Acme splits agents into actor, replay storage, and learner modules, with a Builder abstraction defining full algorithms so the same components run in both single-process and Launchpad-based distributed execution; experience replay is handled by the Reverb storage system, supporting prioritized sampling and RateLimiter control of the ratio between learning and data collection, while offline settings can reuse the learner interface directly via run_offline_experiment. The report describes online algorithms (DQN, R2D2, D4PG, MPO/DMPO, PPO, SAC, TD3, IMPALA), offline algorithms (TD3+BC, CQL, CRR, BVE, REM), and imitation/demonstration learning methods (AIL, SQIL, PWIL, BC, SACfD/TD3fD). Experiments provide baselines on Atari, DeepMind Control, and Gym: continuous control uses 25 seeds (4M steps on DM Control, 25M for humanoid, 10M on Gym), Atari discrete control uses 5 seeds with 200M frames on 5 games; offline experiments use D4RL and RL Unplugged datasets; imitation learning shows performance improving with the number of demonstrations (1, 4, 11); hardware comparisons show TPU-v2 1x1 is 1.7x faster than GPU-V100 and 2x2 is 5.6x faster.

## Practical use

Readers can learn Acme's modular architecture (Actor/Learner/Reverb/Builder/Launchpad) and how each algorithm is implemented, and reproduce the baselines using the released baselines/ directory runfiles and hyperparameter scripts; the report also serves as a reference for comparing offline and imitation learning algorithms within a single framework.

## Evidence and limitations

The report states its learning curves aim to verify implementation correctness and reproduction of published baselines, not to establish rigorous rankings between algorithms; a single hyperparameter configuration is used across all tasks, so per-task tuning could yield higher performance. The speed comparison covers only R2D2 on Pong with 2 seeds, and the Atari discrete experiments use a uniform 200M-frame budget that is not fully comparable to some original papers' larger sample settings.

[Source](https://arxiv.org/pdf/2006.00979)
