# Leveraging Procedural Generation to Benchmark Reinforcement Learning

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/f69f8a1e657fcf2afbe7b2e6fed121f1a3f067660044dda1c2a7f03a4bbaf521.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2020-07-26

This ICML 2020 paper introduces the Procgen Benchmark: 16 procedurally generated game-like environments for evaluating both sample efficiency and generalization in RL, with separately generatable training and test level sets per environment. Environments use a unified 15-dim discrete action space and 64x64x3 RGB observations, support easy/hard difficulty modes, and over 99% of levels are considered solvable. The default protocol trains PPO for 200M timesteps (~24 GPU-hours plus 60 CPU-hours), and generalization evaluation recommends training on 500 levels with zero-shot testing on unseen levels. Key findings: agents overfit badly on small training sets, needing up to 10,000 levels to close the generalization gap; training on a fixed level sequence yields good training performance but near-zero test performance; scaling IMPALA-CNN channels (x1/x2/x4) improves both sample efficiency and generalization while Nature-CNN barely trains; PPO is overall more stable than Rainbow, though Rainbow is better on some environments.

## Practical use

Usable as an open-source benchmark for RL generalization and sample-efficiency research (code at github.com/openai/procgen), with full hyperparameters, normalized score definitions, and experiment protocols for direct reproduction; its training-set-size and model-scale ablations also serve as reference for method design choices.

## Evidence and limitations

Results are based on specific implementations of PPO and Rainbow with only limited hyperparameter sweeps; environments emphasize Atari/Gym Retro-style visual recognition and motor control, with exploration and memory demands avoided by default (requiring separate variants). Protocol choices like 200M timesteps and 500 levels are experimental conventions rather than optimal standards, and generalization conclusions may not extend to more complex or continuous-control settings.

[Source](https://arxiv.org/pdf/1912.01588)
