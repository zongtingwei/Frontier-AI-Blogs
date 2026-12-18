# Fine-tuning GPT-2 from human preferences

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-09-19

This post describes OpenAI's earlier work fine-tuning a 774M-parameter GPT-2 with reinforcement learning from human preferences on two tasks: continuations with positive sentiment and physically descriptive language (based on BookCorpus), and TL;DR / CNN-Daily Mail summarization. The style-continuation tasks needed only 5,000 human four-way comparisons to reach 88% and 86% preference rates over the zero-shot base model on sentiment and descriptiveness respectively, while summarization required 60,000 comparisons with online data collection. The summarization model learned an 'intelligent copy' behavior—mostly copying source sentences but skipping irrelevant openers—and the copy strategy dropped sharply when inputs began with uninformative openers; the authors concluded that labeler preferences misaligned with the intended quality criteria, since copying maximized accuracy while reducing sentence novelty, and joint supervised plus human fine-tuning beat the lead-3 baseline on ROUGE. The post also documents lessons from online data collection, including software complexity, low-latency quality control, and a reward sign-flipping bug, with plans to switch to batched collection.

## Practical use

Useful for understanding early engineering practice in fine-tuning LLMs from human feedback: style tasks worked with ~5k labels while summarization needed 60k and online collection; the analysis of copy behavior and labeler heuristic bias informs annotation instructions and evaluation criteria; lessons on batched data collection, reducing task ambiguity, and Andon-cord-style training stop mechanisms apply to planning RLHF projects.

## Evidence and limitations

Results are based on the GPT-2 era and external labelers (Scale); the 88%/86% style preference rates came from the same labelers used for training, and the summarization model's preference over human reference summaries is attributed by the authors to labeler heuristic misalignment. Accuracy figures are author manual judgments on 30 articles per dataset, and sentence novelty and copy-start statistics are self-reported, so they do not represent later or general-purpose models.

[Source](https://openai.com/index/fine-tuning-gpt-2)
