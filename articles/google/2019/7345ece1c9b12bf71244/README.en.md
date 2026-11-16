# R2D3 Uses Expert Demonstrations for Hard Exploration

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-09-05

The blog introduces R2D3, which stores experience from multiple actors and expert demonstrations in separate replay buffers with separate prioritization. The learner samples batches from both according to demonstration ratio ρ and trains with 5-step double Q-learning and a dueling architecture. Hard Eight comprises procedurally generated, partially observable 3D tasks with variable initial conditions, long action sequences, and sparse rewards; additional experiments reported reasonable behavior on Remember Sensor after using action repeat 4 and stale LSTM states, success across all seeds on Throw Across with 130 demonstrations, and proper stacking on Wall Sensor Stack after an environment bug was fixed.

## Practical use

It provides concrete design ideas for replay sampling, recurrent training, and diagnosing exploration failures in demonstration-assisted reinforcement learning, while highlighting demonstration quality and environment bugs.

## Evidence and limitations

The results are limited to the described simulated suite and settings. “Reasonable behavior” was not quantified, and Throw Across required expanding an initially low-success demonstration set, so the findings do not establish effectiveness on other tasks or in real-world environments.

[Source](https://deepmind.google/blog/making-efficient-use-of-demonstrations-to-solve-hard-exploration-problems)
