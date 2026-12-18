---
article_id: 42a1e70dc061947b5abd
source_content_hash: 561070237cc5e866f287003f73e85306528cde469b185b502ea364df128fee90
source_summary_hash: fc2ed46620130d34c36754bb7e3dfc408251999b48dcf75619773d6b40750bc7
generated_at: '2026-12-18T01:53:45+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: a background job that runs for up to 24 hours while your agent keeps
  working and replying
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-18T01:53:45+00:00'
  input_hash: a3f789da103528331900fdca0098684caa6b85b918a14e4a44bceb7a6ad26ed2
---

# MCP Tasks enters beta on Claude Managed Agents

The blog announced that an MCP server could run a call as an MCP Task in the background for up to 24 hours, while the agent continued working and replying; the result returned to the agent when the task finished. Sessions had to enable async_tools at creation. The beta covered eligible models on the Claude API, Claude Platform on AWS, and Anthropic-managed Claude Models on Google Cloud.

## Practical use

Developers could move time-consuming tool calls into background jobs while keeping sessions responsive and receiving results upon completion.

## Evidence and limitations

The MCP server had to support the MCP Tasks extension and protocol version 2026-07-28; session runtime was billed for the entire task duration, and only eligible models were supported.

[Source](https://claude.com/changelog/mcp-tasks-on-claude-managed-agents)
