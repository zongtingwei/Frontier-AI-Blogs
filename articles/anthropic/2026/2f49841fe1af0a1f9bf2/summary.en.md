---
article_id: 2f49841fe1af0a1f9bf2
source_content_hash: d4783d77f7abce72e805e83dd1d03ef62827cbfa92f7cb7240f0f1c6e18b5e87
source_summary_hash: ebacf23c6ecad4c74ebd47b8facd6efd8fc4a4f91c63bd69a4861764898a94fd
generated_at: '2026-12-13T12:41:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Skills are folders containing instructions, scripts, and resources
  that Claude discovers and loads dynamically
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:07+00:00'
  input_hash: df57cc1bf4a09051065bf94f42d49ef6c5272b09f8e6682a67ffe071f5de7060
---

# Skills explained: How Skills compares to prompts, Projects, MCP, and subagents

Skills are folders containing instructions, scripts, and resources that Claude discovers and loads dynamically via progressive disclosure: about 100 tokens of metadata first, full instructions (<5k tokens) on match, and attached files loaded on demand. The article positions each component: prompts give in-session instructions; Projects provide persistent background knowledge per project (200K context, with RAG expanding to roughly 10x near the limit); subagents are specialized assistants with their own context windows and tool permissions (Claude Code and Agent SDK); MCP connects external data sources. The core distinction: Projects define what to know, Skills define how to do things, MCP handles connections, and Skills handle procedural knowledge.

## Practical use

Helps choose the right Claude building block for a task: use a Skill for repeated prompts, Projects for cross-session context, subagents for independent execution with tool limits, and MCP for external data. Includes a step-by-step competitive-analysis research agent example (Project + MCP + Skill + subagents) and a five-tool comparison table that can be directly reused.

## Evidence and limitations

This is official product documentation reflecting feature and plan limitations at the time (e.g., Projects on paid plans only, subagents only in Claude Code/SDK), and availability may change with updates. The workflow example is for demonstration only, with no measured performance data.

[Source](https://claude.com/resources/articles/skills-explained)
