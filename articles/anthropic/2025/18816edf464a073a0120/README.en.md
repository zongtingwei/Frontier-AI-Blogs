# Introducing Claude Sonnet 4.5

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

The article introduces Claude Sonnet 4.5's capabilities in coding, computer use and long-running tasks, reporting a headline SWE-bench Verified score of 77.2%, an OSWorld score of 61.4%, and observed runs of over 30 hours on complex tasks. Alongside the model come Claude Code checkpoints, API context editing and memory tools, and the Claude Agent SDK for building long-horizon agents; the model ships with ASL-3 safeguards, and the article claims improved alignment behavior and prompt-injection defense.

## Practical use

Useful as a benchmark reference for model selection in coding and computer-use agents, and for appreciating the importance of supporting capabilities like checkpoints, memory, permissions and subagent coordination.

## Evidence and limitations

Scores depend on prompting, reasoning budget, tooling harness and number of runs; the 82.0% high-compute result additionally used parallel attempts and candidate selection. Long-task observations are not a general reliability guarantee, and safety classifiers can still produce false positives.

[Source](https://www.anthropic.com/news/claude-sonnet-4-5)
