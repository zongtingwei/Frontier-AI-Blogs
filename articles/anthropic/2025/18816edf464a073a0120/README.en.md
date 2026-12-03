# Introducing Claude Sonnet 4.5

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

Anthropic released Claude Sonnet 4.5, focused on coding, agentic tasks, and computer use. It scores 77.2% on SWE-bench Verified (10-run average with a 200K thinking budget, 82.0% at high compute) and 61.4% on OSWorld, and the company reports observing the model stay focused on complex multi-step tasks for over 30 hours. Alongside the model, Anthropic released Claude Code checkpoints and a VS Code extension, context editing and memory tools via the API, a Claude Agent SDK built on Claude Code infrastructure, and shipped the model under ASL-3 protections with classifiers for CBRN-related inputs and outputs, calling it its most aligned frontier model to date.

## Practical use

Developers get specific benchmark scores, evaluation configurations, and API pricing ($3/$15 per million tokens); teams building agents can consult the Agent SDK and context management feature documentation.

## Evidence and limitations

Benchmark results and the 'most aligned' claim are Anthropic self-reported, with competitor scores cited from OpenAI and Google public releases; OSWorld and long-task figures are official experiments or observations, and the main SWE-bench score used a specific prompt scaffold.

[Source](https://www.anthropic.com/news/claude-sonnet-4-5)
