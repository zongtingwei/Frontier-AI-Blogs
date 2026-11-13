# Improve Your Prompts in the Developer Console

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-14

The article describes the then-current Anthropic Console prompt improver, which adjusts existing prompts by adding reasoning steps, consolidating and expanding examples, rewriting structure, and prefilling assistant messages. The Workbench also supports structured example management, synthetic example generation, and adding ideal outputs to evaluations; Anthropic reports a 30% classification accuracy gain and 100% word-count adherence in summarization in specific tests, with developers able to iterate based on test feedback.

## Practical use

Offers a reference workflow for prompt migration and iteration: organize examples, set ideal outputs, evaluate, then revise based on failing cases.

## Evidence and limitations

The classification test used 500 Wikipedia articles and the summarization word-count test only 10; these official results cannot be generalized as fixed gains for all tasks, and customer migration experiences are not independent efficiency benchmarks.

[Source](https://claude.com/resources/articles/prompt-improver)
