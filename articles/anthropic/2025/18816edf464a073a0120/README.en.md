# Introducing Claude Sonnet 4.5

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

Anthropic introduces Claude Sonnet 4.5, described officially as its strongest model for coding and building complex agents. Reported results include 77.2% on SWE-bench Verified (average of 10 runs, 200K thinking budget; 82.0% with high-compute setup), 61.4% on OSWorld computer-use tasks, and observed focus on complex multi-step tasks for over 30 hours. Accompanying releases include Claude Code checkpoints and a VS Code extension, API context editing and memory tools, in-app code execution and file creation, and the Claude Agent SDK built on Claude Code infrastructure.

## Practical use

Helps developers understand the model's specific benchmark scores and test configurations (including scaffolding, sampling counts, and prompt additions), plus the product updates and Agent SDK released alongside, to evaluate whether to upgrade and use the SDK for building their own agents.

## Evidence and limitations

The benchmark figures are official or third-party leaderboard (e.g., Vals AI) self-reported results with specific scaffolding and prompt-addition setups, and real-world performance varies by task. The model runs under ASL-3 safeguards where CBRN classifiers may false-positive on benign content, and "Imagine with Claude" is a five-day limited research preview for Max subscribers.

[Source](https://www.anthropic.com/news/claude-sonnet-4-5)
