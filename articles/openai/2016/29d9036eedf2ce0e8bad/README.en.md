# RL²: Training a Fast Adaptation Algorithm through Slow Reinforcement Learning

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/39c4537b080187e8ab02127381efd3c198ab6bbbaeeef72d08c62f4a884926a8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-11-10

RL² encodes a fast reinforcement learning algorithm in a recurrent neural network: an outer loop slowly updates GRU weights with TRPO, while an inner loop receives observations, actions, rewards, and termination flags and accumulates experience in hidden state, retaining memory across episodes of the same task, resetting it between tasks, and optimizing total discounted reward over the entire trial. Evaluation covers random multi-armed bandits, tabular MDPs with 10 states and 5 actions, and ViZDoom visual mazes; bandit performance is generally close to hand-designed baselines but scores 438.9 versus Gittins' 463.7 with 50 arms and 500 interactions, while tabular-task advantages at fewer episodes reverse as the number of episodes increases. Visual experiments train on 5×5 mazes and test on independently generated mazes and 9×9 mazes; in the best run, mean successful-trajectory length falls from 52.4 in the first episode to 39.1 in the second for small mazes, and from 180.1 to 151.8 for large mazes, demonstrating use of prior experience, although initialization effects are substantial and goal locations are sometimes forgotten, with outer-loop optimization identified as the current bottleneck.

## Practical use

The work provides a concrete framework for studying adaptation with limited interaction by separating cross-task weight learning from within-task hidden-state updates. Cumulative reward, short and long interaction budgets, and trajectory changes across episodes offer ways to assess exploration and exploitation.

## Evidence and limitations

Results concern specified task distributions and simulated environments, and provide no guarantee of generalization or optimality on arbitrary new tasks. Visual results come from the best of multiple runs rather than average training performance, and fast adaptation does not imply inexpensive outer-loop training.

[Source](https://arxiv.org/pdf/1611.02779)
