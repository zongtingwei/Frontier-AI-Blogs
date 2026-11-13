# The next evolution of the Agents SDK

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-15

The article covers the Agents SDK's model-native execution framework and sandbox support, integrating configurable memory, file tools, MCP, skills, and AGENTS.md so agents can complete long tasks across files and tools. A manifest uniformly describes inputs, outputs, and storage mounts, and externalized state with snapshot restore enables resuming after container failures; capabilities launched first for Python, with TypeScript, code mode, and subagent capabilities listed as future plans.

## Practical use

An architecture reference for building file-processing, code-execution, and long-running agents, especially for evaluating sandbox portability, credential isolation, and failure-recovery design.

## Evidence and limitations

Isolated execution reduces risk, but the text still says to assume prompt injection and data-exfiltration attacks exist; the article gives no quantitative reliability or performance validation, and future plans should not be treated as released capabilities.

[Source](https://openai.com/index/the-next-evolution-of-the-agents-sdk)
