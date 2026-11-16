# Distributed Prioritized Experience Replay

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/08e650b5dbf6228886979c35d14d9d4f0a6d2c5edfde6e867a8fb63fc9159340.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-03-02

The report presents Ape-X, a distributed architecture that decouples acting and learning in deep RL: hundreds of actors interact with their own environment instances on CPUs, generate experience under a shared network policy, compute initial priorities, and write to a shared centralized replay memory, while a single GPU learner samples the most useful experience by priority, updates the network, and periodically pushes parameters back to actors. Combining this framework with DQN variants (double Q-learning, multi-step returns, dueling networks) yields Ape-X DQN, and with DDPG yields Ape-X DPG. On Atari's 57 games, Ape-X DQN with 360 actors (~50K FPS data generation) and a soft replay cap of 2 million transitions reached 434% median human-normalized score (no-op starts) and 358% (human starts) after 5 days of training, surpassing Rainbow and C51 baselines without per-game tuning; scaling experiments show continuous improvement from 8 to 256 actors, and ablations indicate the main gains come from exploration via more data and reduced overfitting, not from recency or policy diversity alone.

## Practical use

Valuable for distributed RL system designers: it provides actor/learner pseudocode, a TensorFlow implementation of data storage and priority sampling, batching communication and compression strategies, system bottlenecks (CPU as the main replay-server bottleneck), fault tolerance, and systematic experiments on replay capacity, actor count, and exploration diversity.

## Evidence and limitations

Results come from Atari's 57 games and four DeepMind Control Suite continuous-control tasks (Humanoid, Manipulator) in simulation, not real-world data, and Ape-X requires scenarios where data can be generated in parallel—the report explicitly notes it does not suit settings with expensive data acquisition. Baseline scores are taken from their original papers, so experimental setups may not be fully comparable; one training divergence (Wizard Of Wor at replay size 250K in Figure 5) was an incidental observation in auxiliary experiments.

[Source](https://arxiv.org/pdf/1803.00933)
