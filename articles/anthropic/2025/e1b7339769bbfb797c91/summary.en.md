---
article_id: e1b7339769bbfb797c91
source_content_hash: 01839275dae713dcb13db652c82312fcb19c0d011eea357a74a3bb306cc9008d
source_summary_hash: 2297188a3b59617e4cfbaa9a826c0f079214e97a54b6041e6da2b0304f1311af
generated_at: '2026-11-13T10:49:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A single skill can orchestrate multiple MCP servers, while a single
  MCP server can support
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: 90f67059a5c321ad49288f7ace068b057c47b420781afa715c03205c62b8b6c5
---

# Extending Claude's capabilities with skills and MCP servers

The article explains the division of responsibilities between Skills and MCP: MCP provides external tool and data connections, while Skills encode a team's methods, execution order, and delivery standards. Using comparable-company valuation and Notion meeting preparation as examples, it shows how to combine data retrieval, multi-step processing, formatting, and saving results. It recommends keeping generic tool-usage instructions in servers, assigning cross-tool workflows and presentation rules to Skills, and avoiding conflicting instructions between the two; it also notes Agent Skills had been released as an open standard at the time.

## Practical use

Helps teams judge whether a need is tool connectivity or process knowledge, and split reusable servers and skills accordingly, reducing the cost of repeatedly explaining work conventions.

## Evidence and limitations

It is a conceptual explanation with workflow examples, with no quantitative validation of reliability, efficiency, or compliance effects. Consistent execution is a design goal and cannot be assumed merely from configuring Skills and MCP.

[Source](https://claude.com/resources/articles/extending-claude-capabilities-with-skills-mcp-servers)
