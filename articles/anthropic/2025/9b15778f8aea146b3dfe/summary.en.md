---
article_id: 9b15778f8aea146b3dfe
source_content_hash: 429ec3760464619e816b25196ab42b15ca3ff3cf36a0c6cced7718fc50d2401a
source_summary_hash: a9168c6ac3bd1b6828f0324f490a11cf9831e71a9dc6ca3c73d17dd66b7bcc24
generated_at: '2026-12-13T12:41:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reduces the token usage from 150,000 tokens to 2,000 tokens—a time
  and cost saving of 98.7%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:17+00:00'
  input_hash: 3b7e2c83c12270c0b33f6e4968c8a53b0a85171548158a66591d68af136585c4
---

# Code execution with MCP: Building more efficient agents

The Anthropic blog describes letting agents access MCP servers as code APIs via a code execution environment rather than through direct tool calls. Tools are defined as a file tree that the agent reads on demand; the report cites one example where token usage dropped from 150,000 to 2,000 tokens (about 98.7% saved). Intermediate results can be filtered and transformed in the execution environment, sensitive data can be tokenized before entering model context, and agents can persist intermediate state and reusable code as files and Skills.

## Practical use

Offers a concrete implementation pattern for agents connecting to many MCP tools: on-demand loading of tool definitions, filtering large result sets in code, and using control flow instead of multi-turn tool calls—a useful engineering reference for reducing token cost and latency.

## Evidence and limitations

The 98.7% saving comes from a single example in the blog (a Google Drive to Salesforce scenario), not a comprehensive benchmark. The blog notes code execution requires a secure sandbox, resource limits, and monitoring, adding operational and security costs; tokenization and Skills are presented as designs whose effectiveness readers must verify themselves.

[Source](https://www.anthropic.com/research/code-execution-with-mcp)
