# Human-level control through deep reinforcement learning

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/3ae04e292f2882483ad539e24cd532743165afce51d45df4e31bd1e3ed9753bb.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2015-02-26

The paper introduces the Deep Q-Network (DQN), which uses a deep convolutional neural network to learn action-value functions end-to-end from raw pixels and game scores to play Atari 2600 games. To stabilize Q-learning under nonlinear function approximation, it adds two mechanisms: experience replay, which randomly samples past experience to break correlations in observation sequences, and a separate target network updated every C steps to reduce correlation between targets and Q-values. The network takes preprocessed 84x84x4 images as input, with three convolutional layers and a 512-unit fully connected layer, trained on 50 million frames (about 38 days of game time), using identical algorithm, architecture, and hyperparameters across games. On 49 games, DQN outperformed prior best reinforcement learning methods on 43 and exceeded 75% of professional human tester performance on more than half (29); ablations show replay memory, the separate target Q-network, and the convolutional architecture each contribute, and t-SNE visualization shows learned state representations generalize to human player data.

## Practical use

A foundational reference for deep reinforcement learning, explaining the principles and ablation evidence behind experience replay and target networks; complete architecture and training details (hyperparameter tables, evaluation protocol) are given in Methods, useful for research and reproducing DQN-style algorithms.

## Evidence and limitations

Evaluation covers only 49 Atari 2600 games; human comparisons are based on average scores from roughly 2 hours of practice, at most 5 minutes per game, and 30 evaluation episodes, with audio disabled for both humans and agents. Rewards were clipped to [-1,1] during training, which may lose discrimination between reward magnitudes; performance remains poor on games requiring long-horizon planning (e.g., Montezuma's Revenge); hyperparameters came from informal search on 5 validation games rather than systematic grid search, and no domains beyond Atari were tested.

[Source](https://deepmind-media.storage.googleapis.com/dqn/DQNNaturePaper.pdf)
