# OpenAI Retro Contest Results: PPO and Rainbow-Based Improvements Lead

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-06-22

The blog presents the results of the first Retro Contest, a reinforcement learning competition testing generalization from past experience: over two months, 923 teams registered, 229 submitted solutions, and the automated evaluation system ran 4,448 evaluations. Final evaluation used 11 hand-designed Sonic levels with 3 runs each; winner Dharmaraja scored 4,692 out of a theoretical maximum of 10,000, and the top three entries were all based on adjusted or extended versions of existing algorithms such as PPO and Rainbow. At the time, the blog claimed the results showed the Sonic benchmark was hard to game with contest-specific tricks, and announced plans for a second round of the contest months later.

## Practical use

Provides details on the evaluation design of this transfer learning benchmark and the winning approaches: the champion used RGB images, an augmented action space, and rewards based on perceptual hashing of newly visited states; runner-up mistake improved on the Rainbow baseline with n-step Q-learning, extra CNN layers, and shorter target update intervals; third place aborg used additional training levels and hyperparameters tuned for fast learning. These serve as reference material for research on rapid adaptation in reinforcement learning.

## Evidence and limitations

The results and conclusions come from the official contest report at the time and only reflect performance on rapid adaptation tasks in Sonic levels. The leaderboard's test set consisted of five low-quality self-built levels with overfitting risk, which is why an independent test set was used for final evaluation; some mentioned approaches (e.g., DeepMimic, YOLO) did not work, and the planned second round was only a statement of intent at the time.

[Source](https://openai.com/index/retro-contest-results)
