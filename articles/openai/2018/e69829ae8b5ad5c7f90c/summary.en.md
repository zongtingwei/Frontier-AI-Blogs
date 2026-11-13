---
article_id: e69829ae8b5ad5c7f90c
source_content_hash: 38d078ca2ec3826e3a0da31f4300ab92d017d573256ace60209c7d4eefaba8d0
source_summary_hash: c2cb790c3d9dd92e4401e61c15e65630b3348c64d60dfa3b70d6dfb697b2c783
generated_at: '2026-11-13T15:28:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The tasks include pushing, sliding and pick & place with a Fetch robotic
  arm
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 6dbd999e988c88eafe3d4f50e875fb2952bda4f9601304b9f1261a583824f869
---

# OpenAI Multi-Goal Reinforcement Learning: Robotics Environments and DDPG+HER Benchmarks

OpenAI's 2018 technical report introduces a MuJoCo continuous-control suite integrated into OpenAI Gym, comprising four tasks for the 7-degree-of-freedom Fetch arm—FetchReach, FetchPush, FetchSlide, and FetchPickAndPlace—and four for the 24-joint Shadow Dexterous Hand—HandReach, HandManipulateBlock, HandManipulateEgg, and HandManipulatePen—with rotation-only, full-goal, and other difficulty variants; all tasks use sparse binary rewards and dictionary entries such as desired_goal and achieved_goal, while the new gym.GoalEnv interface exposes reward recomputation to support HER-style goal substitution. Benchmarks compare DDPG and DDPG+HER under sparse and dense rewards: all configurations solve FetchReach, DDPG+HER substantially outperforms DDPG on the remaining Fetch and hand tasks, sparse rewards with HER perform best, and plain DDPG often fails to learn effective hand-task policies; training uses 19 CPU cores on one machine, with 50 epochs, approximately 4.75 million steps, for Fetch tasks and HandReach, and 200 epochs, approximately 38 million steps, for the other hand-manipulation tasks, reporting median test success rates and interquartile ranges across five random seeds. The report's second part proposes research questions on automatic hindsight-goal generation, unbiased HER, combining HER with hierarchical RL, multi-step returns, and target-network update frequency, and identifies HandManipulatePen as particularly difficult and not fully solved even by HER.

## Practical use

The report supplies a ready-to-use standard environment suite, a goal-based API with reward recomputation and FlattenDictWrapper compatibility, complete hyperparameters, and benchmark curves for reproducing experiments and testing new algorithms. Its open questions also provide starting points for multi-goal RL and HER research.

## Evidence and limitations

All experiments use MuJoCo simulation, with no transfer to real robots, and the environments and OpenAI Baselines implementations reflect their 2018 state. The report warns that FetchReach is so simple that even some flawed implementations can succeed, making it insufficient as a sole basis for conclusions, while HandManipulatePen remained unsolved in the reported experiments.

[Source](https://arxiv.org/pdf/1802.09464)
