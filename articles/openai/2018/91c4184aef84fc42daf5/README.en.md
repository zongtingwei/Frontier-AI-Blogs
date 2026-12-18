# Improving language understanding with unsupervised learning

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-06-11

OpenAI describes a two-stage GPT-style system: unsupervised pretraining on large text corpora with a language modeling objective, followed by fine-tuning on smaller supervised datasets. It achieved then-best results on SNLI, MNLI, RACE, ROCStories, COPA, GLUE and more—e.g., GLUE from 68.9 to 72.8, COPA from 71.2 to 78.6, with large record gains on COPA, RACE, and ROCStories—and reported zero-shot transfer plus sentiment analysis (~80% accuracy on the Stanford Sentiment Treebank). Pretraining took about a month on 8 GPUs.

## Practical use

Explains the concrete combination of Transformers with unsupervised pretraining, gives quantified benchmark results of the time, and lists limitations such as compute cost and fragile generalization—a useful reference for studying the approach.

## Evidence and limitations

Results are officially reported benchmark scores from the time, reflecting evaluation performance rather than real-world use. Tasks like RTE (56.0) did not beat the then-best; zero-shot QA fell below simple baselines; and the post itself notes biases learned from text and fragile generalization.

[Source](https://openai.com/index/language-unsupervised)
