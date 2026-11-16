# ReQueST: Learning Human Objectives by Evaluating Hypothetical Behavior

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d1734a19d6f8dcd11b4b351afde63c6027493f054b0a2b6c1b842cc803d2de83.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-03-24

This technical report proposes ReQueST (reward query synthesis via trajectory optimization), an algorithm for interactively learning a user's reward model in RL settings where the reward function and unsafe states are unknown. It trains initial-state generation and forward dynamics models from offline policy data, synthesizes hypothetical behaviors via trajectory optimization for users to label rewards, and trains a neural reward model using four acquisition functions (maximize uncertainty, maximize predicted reward to detect reward hacking, minimize predicted reward to safely explore unsafe states, maximize novelty), with a regularization constant lambda trading off query realism versus informativeness. Evaluation uses a simulated user in three domains (MNIST classification, 2D navigation, and OpenAI Gym image-based Car Racing); the report states the learned reward model transfers to new environments with different initial-state distributions and achieves at least 2x better final performance than baselines, that in 2D navigation it classifies 100% of unsafe states as unsafe and deploys an agent that avoids unsafe states versus a 75% failure rate for baseline agents, and that baseline deployed agents crash frequently while this method never actually visits unsafe states. The reward model is represented as an ensemble of state-transition classifiers (good/unsafe/neutral), with deployment using an MPC model-based RL agent.

## Practical use

Useful for learning how to actively learn reward models by synthesizing hypothetical queries with generative models: the design and combination of four acquisition functions, modeling uncertainty with classifier ensembles, tuning lambda for realism vs. informativeness, and deploying the learned reward model with MPC. The ablations (removing each acquisition function helps performance vary by domain) and lambda sweeps are directly relevant for designing active reward-learning experiments.

## Evidence and limitations

All experiments use a simulated user (auto-labeled by the true reward function), so real human users are untested. The three domains are small-scale, so extrapolation to more complex real environments is uncertain; the method depends on generative dynamics models learnable from offline data, which the report itself notes is hard in complex visual settings; directly optimizing equation (6) in Car Racing produced unintelligible queries requiring extra regularization; some setups (e.g., the artificial train/test initial-distribution shift in navigation) were deliberately constructed, making this a reference-grade research result.

[Source](https://arxiv.org/pdf/1912.05652)
