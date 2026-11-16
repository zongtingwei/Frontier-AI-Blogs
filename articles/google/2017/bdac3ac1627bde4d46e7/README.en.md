# Count-Based Exploration with Neural Density Models

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c86331629e8ca724ab005546e46313cb24af87518e1ad170e0e46a32cbdc60c2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-06-14

This report studies exploration in non-tabular reinforcement learning using pseudo-counts derived from density models, relaxing the strict assumptions of Bellemare et al.'s prior method (online single-pass training, learning rate decaying as n−1, and learning positivity). The authors design a lightweight PixelCNN variant (2 gated residual blocks, 16 feature maps) trained fully online on 3-bit grayscale 42×42 Atari frames, computing pseudo-counts with a constant learning rate of 0.001 plus PG decay c·n^(−1/2) (c=0.1), with negative prediction gains thresholded to 0. Adding the pseudo-count bonus (N̂(x))^(−1/2) to DQN (DQN-PixelCNN) beats DQN-CTS on 52 of 57 Atari games by max score and 51 by AUC, substantially surpassing baselines on hard-to-explore sparse-reward games like Montezuma's Revenge, Private Eye, and Venture. The bonus also improves sample efficiency of a Retrace(λ)-based Reactor agent. Analysis shows density model quality determines exploration signal quality, and mixed Monte Carlo (MMC) updates are a key enabler in sparse-reward settings—neither MMC alone nor the exploration bonus alone makes training progress on Montezuma's Revenge, only their combination does. Training with only intrinsic curiosity reward (no environment reward) also suffices to produce high-scoring agents.

## Practical use

Provides reproducible practical guidance for designing density-model-based exploration bonuses in sparse-reward environments, including the simplified PixelCNN architecture choice, online training and learning-rate scheduling trade-offs, sensitivity analysis of the PG scaling constant c (robust within 1–2 orders of magnitude), and ablations on MMC and multi-step methods in exploration.

## Evidence and limitations

Evaluation is limited to 57 Atari 2600 games in the Arcade Learning Environment and is unverified elsewhere; high PG scaling improves peak scores but harms long-term stability, MMC's on-policy nature increases learning variance and can hurt performance on some games (e.g., Ms. Pac-Man, Breakout), and the Reactor agent underuses the exploration bonus on sparse-reward games with only hypothetical explanations. Reported comparisons use 3 seeds, and some conclusions (e.g., the model quality–exploration link) are empirical analysis.

[Source](https://arxiv.org/pdf/1703.01310)
