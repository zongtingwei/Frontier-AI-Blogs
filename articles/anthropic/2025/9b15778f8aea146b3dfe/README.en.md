# Code execution with MCP: Building more efficient agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-04

The article proposes presenting MCP tools as code APIs so agents can load interfaces on demand and perform filtering, loops, and cross-tool data passing in an execution environment, reducing context consumed by tool definitions and intermediate results. A worked example cut token usage from 150,000 to 2,000, and the piece covers sensitive-data tokenization, file-state persistence, and code reuse, noting that running generated code requires sandboxing, resource limits, and monitoring.

## Practical use

Useful for agents connecting many tools or handling large data results; offers implementation ideas for on-demand tool discovery, aggregation at execution time, and limiting returned content.

## Evidence and limitations

The 98.7% reduction comes from one example in the article and cannot be treated as a universal gain across tasks. Privacy protection depends on specific execution and data-flow controls, and secure runtime environments add operational cost.

[Source](https://www.anthropic.com/research/code-execution-with-mcp)
