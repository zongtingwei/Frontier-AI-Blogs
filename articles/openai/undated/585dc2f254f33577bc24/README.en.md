# Safety Gym: A Constrained Benchmark for Safe Exploration in Deep Reinforcement Learning

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/08dae8a4fd032874021c98d12dfc7e61eed148dcaff0e222aed30e81bed1f8c1.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes standardizing constrained reinforcement learning as the main formalism for safe exploration, separating safety specifications from task-performance specifications through cost functions and thresholds within constrained Markov decision processes (CMDPs), and introduces Safety Gym, built on the OpenAI Gym interface and MuJoCo simulator. The suite combines three robots (Point, Car, and Doggo), three tasks (Goal, Button, and Push), and three difficulty levels into 18 constrained high-dimensional continuous-control environments plus nine unconstrained debugging environments, randomizes layouts each episode to require generalization, and recommends evaluating final-policy return, constraint satisfaction, and average cost rate throughout training. Experiments with TRPO, PPO, their Lagrangian variants, and CPO use a shared cost threshold d=25, 1,000-step episodes, and three random seeds per environment: unconstrained algorithms earn high returns through unsafe behavior, demonstrating a genuine task–safety trade-off; Lagrangian methods generally maintain constraints, whereas CPO has normalized constraint violation of 0.593 on SG18 and fails to satisfy constraints reliably, contrary to Achiam et al.'s 2017 findings, and although unconstrained RL learns complex locomotion on the quadruped Doggo, the tested constrained algorithms struggle to learn safe locomotion.

## Practical use

Researchers can reuse the environment-building tools, SG6 and SG18 environment sets, and normalized metric definitions to benchmark constrained RL algorithms. The arguments for separating safety specifications from task rewards and using cost rate to measure safety regret throughout training can also inform method design.

## Evidence and limitations

Findings come from MuJoCo simulations with three random seeds and manually tuned hyperparameters that the report acknowledges do not represent the best performance of each algorithm class. The CPO implementation omits the original paper's learning-failure predictor, all tested algorithms fail in some settings such as Doggo, and the results should not be generalized to real robots or broader algorithm sets.

[Source](https://cdn.openai.com/safexp-short.pdf)
