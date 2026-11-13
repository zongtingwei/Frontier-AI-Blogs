# A Large-Scale Study of Curiosity-Driven Learning: Feature Choice, Transfer, and Limits from Randomness

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/281286c46691742b94e901aa0ff1eada4a16738854191c051ed12849b18d8005.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-08-13

The report studies curiosity based on dynamics-prediction error in 54 simulated environments, covering 48 Atari games, Super Mario Bros., robot simulations, two-player Pong, and three-dimensional mazes; its core pure-exploration experiments use mean squared next-state feature-prediction error as intrinsic reward, optimize policies with PPO, remove episode-termination signals, and compare raw pixels, fixed random features, variational-autoencoder features, and inverse-dynamics features. The main text reports that inverse-dynamics and random-feature agents exceed random-policy scores in 75% and 70% of Atari games respectively, with external rewards used only for evaluation in these experiments; increasing parallel Mario environments to 2,048 enables exploration of 11 distinct levels, while cross-level fine-tuning suggests that inverse-dynamics features transfer more readily than random features under the tested color-scheme changes. In separate maze experiments combining curiosity with sparse external rewards, curiosity-assisted agents usually learn to reach the goal while external-reward-only controls fail in every trial; adding a randomly changing television substantially slows learning, showing that prediction error can reward irreducible randomness, while large-batch training results do not establish improved sample efficiency.

## Practical use

The work provides a reference for designing exploration experiments without external rewards: establish fixed-random-feature baselines, compare the transfer benefits of learned features, and investigate the sources of gains by removing termination signals, separating training rewards from evaluation scores, and adding random distractions.

## Evidence and limitations

Results are confined to simulated environments, game scores are only proxies for exploration quality, some games perform below random policies, most curves aggregate just three seeds, and transfer evidence covers only a few Mario conditions. Supplementary sparse-reward experiments do not tune the reward-combination weights, the main text reports improvement in four of five games while appendix means improve in only three, and Mario transfer-level identifiers differ between the text and figure, limiting precise reproduction and broad generalization claims.

[Source](https://arxiv.org/pdf/1808.04355)
