---
article_id: 8befc30ac765ba8adae6
source_content_hash: 389ff599df6c5d3d2c8e06acc8729cd169b1f2d8b5d754142ce4ecac19cbb26d
source_summary_hash: 0abfd6ee6c758f886454fea5ac1eb0fa02e48b48f105090e11ab95d0fa7bb4f7
generated_at: '2026-12-31T05:26:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Skills over MCP is generally available in Claude and Claude Code, on
  by default for Pro, Max, and Ultra plans.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:56+00:00'
  input_hash: 4d8e6b59ced0b887b7aba0042bdf391ceeb9c0469d269c3f1acb5b3440830565
---

# MCP servers can now ship skills, run tasks, and more with Claude

Anthropic announced that Skills over MCP is generally available in Claude and Claude Code: MCP servers can ship skills alongside tools, and Claude loads them only when needed to reduce context usage, with skills updating with the server and requiring no extra installation. Tasks and Elicitation are also generally available: Tasks let servers run long operations in the background while Claude continues working and retrieves results later, and Elicitation lets servers pause mid-execution to request user input via forms or links, as Supabase does to confirm costs before creating paid projects or running destructive SQL. A File Uploads extension is upcoming, allowing PDFs, spreadsheets, and images to be passed directly to servers without going through the context window.

## Practical use

Developers can follow the documentation to add Skills, Tasks, Elicitation, and File Uploads support to MCP servers; these features are part of the open MCP specification and extensions and work in any compatible client. Users can also see how connectors like Shopify, HubSpot, and Atlassian use these capabilities for multi-step workflows.

## Evidence and limitations

The reported effects and use cases are blog descriptions and vendor claims (e.g., tool search cutting over 85% of tool-definition context usage in multi-server setups), and File Uploads was not fully released at publication. Feature rollout differs by plan: Skills over MCP is on by default for Pro, Max, and Ultra but off by default for Team and Enterprise, requiring organizations to enable it.

[Source](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more)
