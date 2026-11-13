# Evaluate prompts in the developer console

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-07-09

The article describes the prompt generation, testing, and evaluation workflow then added to the Anthropic Console, where Claude 3.5 Sonnet can draft a prompt from a task description and automatically generate input test cases. Developers can add cases manually or import them from CSV, adjust variable generation requirements and run them in batches, then compare outputs from multiple prompt versions side by side and rate them on a five-point scale with domain experts to judge whether changes improve response quality.

## Practical use

Offers a borrowable prompt-iteration workflow: fix a test set, compare version outputs, and add domain-expert ratings to reduce reliance on judging quality from a few examples.

## Evidence and limitations

It is a feature description without quantified efficiency or quality gains; the representativeness of auto-generated test cases and the consistency of expert ratings still need validation in specific applications.

[Source](https://claude.com/resources/articles/evaluate-prompts)
