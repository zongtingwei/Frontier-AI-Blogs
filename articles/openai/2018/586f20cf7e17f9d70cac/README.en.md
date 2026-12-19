# Reinforcement Learning with Prediction-Based Rewards

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-10-31

This post describes OpenAI's Random Network Distillation (RND) exploration method, where an agent predicts the output of a fixed randomly initialized neural network on the next state, with prediction error serving as an intrinsic exploration reward. Because the prediction target is deterministic and within the predictor's representable range, the method avoids the noisy-TV problem that plagued earlier next-state-prediction approaches. On Montezuma's Revenge, large-scale experiments with 1024 rollout workers averaged 10K return over 9 runs (best 14.5K), finding 20-22 rooms each time; in smaller long-running experiments, one run reached 17.5K, cleared the first level, and found all 24 rooms, exceeding average human performance on that game for the first time.

## Practical use

Useful for understanding how to design prediction-error-based intrinsic rewards and how to handle intrinsic and extrinsic reward streams separately using PPO with dual value heads. A reference implementation reproducing the paper's results is released, and the post shows that implementation details (feature saturation, reward scaling, bug fixes) significantly affect performance.

## Evidence and limitations

Results are self-reported Atari experiments, with notable variation across experimental scales and runs. The related curiosity-based learning work without environment rewards, done with UC Berkeley and tested in over 50 environments, showed agents achieving game goals in only some environments with uneven behavior; future directions are merely author suggestions.

[Source](https://openai.com/index/reinforcement-learning-with-prediction-based-rewards)
