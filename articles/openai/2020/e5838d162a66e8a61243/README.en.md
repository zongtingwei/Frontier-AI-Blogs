# Learning to summarize with human feedback

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-09-04

The article describes collecting pairwise human preference labels on summaries, training a reward model, and then optimizing the summarization model with reinforcement learning. OpenAI reported that its 1.3B-parameter feedback-trained model outperformed a 12B-parameter purely supervised model in labeler evaluations, and, after training on Reddit data, transferred to CNN/DailyMail news summarization without further fine-tuning. The study also found that over-optimizing the reward model degrades actual summary quality.

## Practical use

Provides a complete research paradigm for human-feedback training and demonstrates the importance of labeler quality management, length control, and checks for reward over-optimization.

## Evidence and limitations

Results depend on specific labeler preferences, and beating dataset reference summaries does not equal reaching top human quality; models still fabricate or exhibit bias, and there was no direct comparison against equally-budgeted high-quality demonstration training.

[Source](https://openai.com/index/learning-to-summarize-with-human-feedback)
