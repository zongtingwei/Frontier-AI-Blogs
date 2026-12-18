# Learning to Summarize with Human Feedback

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-09-04

The blog describes OpenAI's use of reinforcement learning from human feedback (RLHF) to train summarization models: they first collected about 65K pairwise summary comparisons to train a reward model, then fine-tuned a GPT-3-style model with PPO (with KL penalty, one million episodes total). The resulting 1.3B-parameter model outperformed a 12B model trained only with supervised learning, and a model trained on Reddit TL;DR transferred to CNN/DailyMail news summarization without further fine-tuning. For data quality, the authors report hiring roughly 80 hourly-paid contractor labelers, with training, interface design, and consistency monitoring used to maintain labeling quality.

## Practical use

Serves as a concrete reference for the RLHF training pipeline, including reward model training, PPO optimization, tuning the KL coefficient to curb overfitting, and label quality control; the transfer experiments show the learned skill is not confined to the training domain.

## Evidence and limitations

Results rest on human preference evaluations rather than objective metrics; after controlling for summary length, the 6.7B model's preference rate fell from 70% to 65%, indicating some gains came from length bias. The authors report the model still produces inaccurate summaries, achieving a perfect overall score only 45% of the time (below human level); the data comes from lightly moderated Reddit posts and may yield biased or offensive summaries; fine-tuning the 6.7B model took about 320 GPU-days, and the blog reflects the research state at the time.

[Source](https://openai.com/index/learning-to-summarize-with-human-feedback)
