# Learning to Summarize with Human Feedback: Training a Text Summarization Model with RLHF

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-09-04

OpenAI's blog describes training an English summarization model with RLHF: first supervised fine-tuning of GPT-style models (mainly 1.3B and 6.7B parameters) on the Reddit TL;DR dataset, then training a reward model on about 65,000 human preference comparisons, and finally PPO-based reinforcement learning fine-tuning with a KL penalty. The 1.3B human-feedback model beat a 12B supervised-only model, and summaries from the 1.3B and 6.7B models were preferred over the original post TL;DRs by annotators; the approach transferred to CNN/DailyMail news without further fine-tuning, where the 6.7B model scored above human reference summaries when summary length was controlled.

## Practical use

Useful for learning the concrete four-step RLHF training pipeline, data quality controls (roughly 80 contracted labelers with onboarding and consistency monitoring), and experimental evidence that reward model overoptimization degrades summary quality, relevant to research on human-feedback training and reward model proxy problems.

## Evidence and limitations

Evaluations relied on OpenAI-hired labeler preferences and 1-7 human ratings rather than independent benchmarks; with length controlled, the 6.7B preference rate dropped from 70% to 65%, indicating some gains came from longer summaries. Models achieved full overall scores in only 45% of 7-point evaluations and can produce inaccurate summaries; training data came from lightly moderated Reddit posts and may yield biased or offensive content. RL fine-tuning of the 6.7B model took about 320 GPU-days, and the blog reflects experiments at the time, not current product capabilities.

[Source](https://openai.com/index/learning-to-summarize-with-human-feedback)
