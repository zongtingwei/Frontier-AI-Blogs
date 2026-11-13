# Claude 3.5 Haiku on AWS Trainium2 and model distillation in Amazon Bedrock

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-03

The article describes two optimization paths then in preview on Amazon Bedrock: latency-optimized inference for Claude 3.5 Haiku on Trainium2, with an officially claimed speed gain of up to 60%, and distilling Claude 3.5 Sonnet as a teacher into Claude 3 Haiku so the student approaches teacher accuracy on specific tasks. Bedrock automates synthetic data generation, training evaluation, and hosting, and the announcement also lists latency-optimized inference pricing alongside a price cut for the standard version, distinguishing the two cost structures.

## Practical use

It helps distinguish general inference acceleration from task-specific distillation, useful for planning validation and cost comparisons in high-frequency RAG, data analysis, or real-time interaction scenarios.

## Evidence and limitations

The speed gain is an officially reported maximum with test conditions undisclosed, and the near-Sonnet accuracy applies only to specific tasks, not overall capability. Preview status, regions, and pricing reflect the time of the announcement.

[Source](https://claude.com/resources/articles/trainium2-and-distillation)
