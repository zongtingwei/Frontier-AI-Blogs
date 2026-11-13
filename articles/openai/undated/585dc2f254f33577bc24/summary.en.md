---
article_id: 585dc2f254f33577bc24
source_content_hash: 52e1c545a986390cf368fab23338e1c4caa6df3c0a7b59c154ed616f584419a5
source_summary_hash: 33c01a3a0bb32bc54270edb52f74b8a1e41c09a2c5bb20d2b489a2aa46f51b14
generated_at: '2026-11-13T15:31:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we propose to standardize constrained RL as the main formalism for
  safe exploration
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: c331994a783d85a5f404bb77b4811078e4939b2d75524f484e4c88c7d842d875
---

# Safety Gym: A Constrained Benchmark for Safe Exploration in Deep Reinforcement Learning

The report proposes standardizing constrained reinforcement learning as the main formalism for safe exploration, separating safety specifications from task-performance specifications through cost functions and thresholds within constrained Markov decision processes (CMDPs), and introduces Safety Gym, built on the OpenAI Gym interface and MuJoCo simulator. The suite combines three robots (Point, Car, and Doggo), three tasks (Goal, Button, and Push), and three difficulty levels into 18 constrained high-dimensional continuous-control environments plus nine unconstrained debugging environments, randomizes layouts each episode to require generalization, and recommends evaluating final-policy return, constraint satisfaction, and average cost rate throughout training. Experiments with TRPO, PPO, their Lagrangian variants, and CPO use a shared cost threshold d=25, 1,000-step episodes, and three random seeds per environment: unconstrained algorithms earn high returns through unsafe behavior, demonstrating a genuine task–safety trade-off; Lagrangian methods generally maintain constraints, whereas CPO has normalized constraint violation of 0.593 on SG18 and fails to satisfy constraints reliably, contrary to Achiam et al.'s 2017 findings, and although unconstrained RL learns complex locomotion on the quadruped Doggo, the tested constrained algorithms struggle to learn safe locomotion.

## Practical use

Researchers can reuse the environment-building tools, SG6 and SG18 environment sets, and normalized metric definitions to benchmark constrained RL algorithms. The arguments for separating safety specifications from task rewards and using cost rate to measure safety regret throughout training can also inform method design.

## Evidence and limitations

Findings come from MuJoCo simulations with three random seeds and manually tuned hyperparameters that the report acknowledges do not represent the best performance of each algorithm class. The CPO implementation omits the original paper's learning-failure predictor, all tested algorithms fail in some settings such as Doggo, and the results should not be generalized to real robots or broader algorithm sets.

[Source](https://cdn.openai.com/safexp-short.pdf)
