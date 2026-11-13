# How Fyxer built an AI executive assistant people trust

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-14

The article describes how Fyxer combined experience from over 500,000 hours of executive assistant workflows with OpenAI models, using 30-50 specialized models to split email classification, intent detection, memory retrieval, and reply generation. The team applied supervised fine-tuning and LoRA for tasks, converted user edits of drafts before and after into DPO preference data, and used A/B testing for release decisions. The company reports 53% of drafts were accepted without edits at the time, and over 90% of users still paid and used the product daily on day 90.

## Practical use

A useful reference for products heavily dependent on personal tone and relationship context: iterate by combining real business data, narrow-task models, selective memory, and user edit feedback.

## Evidence and limitations

Acceptance rates, retention, and model advantages are company-reported and from internal evaluations without disclosed sample sizes or test designs; acceptance without edits does not mean content is objectively correct, and broader autonomous coordination remains a development goal.

[Source](https://openai.com/index/fyxer)
