# Neural Episodic Control: Fast-Learning Deep RL Agents Based on a Differentiable Neural Dictionary

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c361bf9b2da337893a5072143127b74904178e79d14a430471fb26ca2a1e09e5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-03-06

The report proposes Neural Episodic Control (NEC), addressing three causes of poor data efficiency in deep RL: slow experience absorption due to small learning rates, networks underestimating large rewards under sparse rewards, and Q-learning's slow step-by-step reward propagation. NEC uses a differentiable neural dictionary (DND) per action: a convolutional network produces slowly changing keys h, the dictionary returns rapidly updated Q-value estimates via kernel-weighted sums, writes are append-only, and large-capacity memory is queried with kd-tree approximate nearest neighbors (p=50). Value targets are N-step Q estimates (N=100) mixing on-policy Monte Carlo returns with off-policy bootstrapping; existing keys get tabular Q updates with a high learning rate α, while the embedding network is trained with a lower learning rate via RMSProp. Evaluation on 57 Atari games, against small-sample hyperparameter-sweep variants of DQN, A3C, and MFEC baselines, shows NEC is much faster in early learning: median human-normalized score of 72.0% within 20M frames, far above Prioritised Replay's 38.6%; 54.6% at 10M frames with about 25% of games at human level, and the report claims an order of magnitude fewer environment interactions than Prioritised Replay. However, by 40M frames (~185 hours of gameplay) Prioritised Replay overtakes NEC on average; NEC and MFEC do not need reward clipping and perform better on games like Bowling and Frostbite by maximizing the true score.

## Practical use

Useful for understanding semi-tabular value functions and DND design details, the implementation of N-step Q targets and fast value updates, and quantitative per-frame data-efficiency benchmarks across Atari algorithms (Tables 1/2 and per-game scores on 57 games); a good reference for research on memory-augmented RL or early learning speed optimization.

## Evidence and limitations

Conclusions rest on the 2017 Atari 2600 57-game evaluation with the report's own hyperparameter choices, comparing only then-public baselines (DRQN and FRMQN were not directly compared due to incomplete results); NEC's long-run final performance falls short of Prioritised Replay, with improvements left to future work. The authors' explanation of the learning speedup (the combination of DND, N-step estimates, and stable representations) is speculative and untested in other domains.

[Source](https://arxiv.org/pdf/1703.01988)
