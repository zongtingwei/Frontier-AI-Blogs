# Code execution with MCP: Building more efficient agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-04

The Anthropic blog describes letting agents access MCP servers as code APIs via a code execution environment rather than through direct tool calls. Tools are defined as a file tree that the agent reads on demand; the report cites one example where token usage dropped from 150,000 to 2,000 tokens (about 98.7% saved). Intermediate results can be filtered and transformed in the execution environment, sensitive data can be tokenized before entering model context, and agents can persist intermediate state and reusable code as files and Skills.

## Practical use

Offers a concrete implementation pattern for agents connecting to many MCP tools: on-demand loading of tool definitions, filtering large result sets in code, and using control flow instead of multi-turn tool calls—a useful engineering reference for reducing token cost and latency.

## Evidence and limitations

The 98.7% saving comes from a single example in the blog (a Google Drive to Salesforce scenario), not a comprehensive benchmark. The blog notes code execution requires a secure sandbox, resource limits, and monitoring, adding operational and security costs; tokenization and Skills are presented as designs whose effectiveness readers must verify themselves.

[Source](https://www.anthropic.com/research/code-execution-with-mcp)
