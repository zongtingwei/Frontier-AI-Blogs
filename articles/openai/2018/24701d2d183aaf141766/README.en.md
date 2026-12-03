# Iterated Amplification: A Technical Report on Supervising Strong Learners by Amplifying Weak Experts

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/5ba134ec379dd65a31507e19da81b14d9aebed6fe55e475be6d7e58ea38cc12f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-10-19

The report proposes Iterated Amplification, a training strategy where a human expert H can invoke multiple copies of the current agent X to decompose complex questions into subquestions and combine subanswers, producing AmplifyH(X) as a training signal; X imitates this composite system via supervised learning, requiring no external reward function. To reduce the human burden, a human predictor H′ is trained to imitate H's decomposition and combination decisions, and X learns from AmplifyH′(X). Using a Transformer encoder-decoder architecture, experiments ran on 5 combinatorial algorithm tasks (power permutation, sequential assignment evaluation, wildcard search, shortest path, union-find) with hardcoded decomposition algorithms replacing humans, task difficulty scaling curricularly from 8 to 64. Iterated Amplification effectively learned these complex behaviors, with at most moderate slowdown versus supervised learning on ground-truth labels and roughly twice the compute per problem; learning to decompose required only thousands to over twenty thousand oracle calls, far fewer than the tens of millions of samples needed for supervised learning. The report stresses multiple simplifications: hardcoded algorithms replaced human decomposition, tasks had algorithmic training signals, and X was trained only with supervised learning, so results do not show whether humans can effectively decompose complex tasks in the real world.

## Practical use

Useful for researchers interested in reward-function-free training methods in AI alignment: the report details the Iterated Amplification training procedure, four-way parallel data generation, task decomposition examples (such as transit system design evaluation), and Transformer implementation details and hyperparameters, serving as a primary reference for recursive amplification methods.

## Evidence and limitations

Experiments covered only algorithmically decomposable combinatorial toy tasks with humans replaced by hardcoded algorithms, so they cannot establish feasibility on real complex tasks; sample complexity is expected to increase substantially in realistic settings. The report itself states that removing these simplifications is future work, so conclusions are of reference value only.

[Source](https://arxiv.org/pdf/1810.08575)
