---
article_id: 9b15778f8aea146b3dfe
source_content_hash: 75e58ce4f7cb83d6a93a8065580430b46964fab48bcdbd9ac1ac1a24d752788b
source_summary_hash: 3d5ed605bc01067cd7fd1c3075db08ae5b3f8733a6fef1fac488827fec2cc694
generated_at: '2026-11-13T10:49:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: agents can load only the tools they need and process data in the execution
  environment
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: 69137d19501fa516f4b6a860c03ee949797598c5a40b20f2c5ab05079fa82669
---

# Code execution with MCP: Building more efficient agents

The article proposes presenting MCP tools as code APIs so agents can load interfaces on demand and perform filtering, loops, and cross-tool data passing in an execution environment, reducing context consumed by tool definitions and intermediate results. A worked example cut token usage from 150,000 to 2,000, and the piece covers sensitive-data tokenization, file-state persistence, and code reuse, noting that running generated code requires sandboxing, resource limits, and monitoring.

## Practical use

Useful for agents connecting many tools or handling large data results; offers implementation ideas for on-demand tool discovery, aggregation at execution time, and limiting returned content.

## Evidence and limitations

The 98.7% reduction comes from one example in the article and cannot be treated as a universal gain across tasks. Privacy protection depends on specific execution and data-flow controls, and secure runtime environments add operational cost.

[Source](https://www.anthropic.com/research/code-execution-with-mcp)
