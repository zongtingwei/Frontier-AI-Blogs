---
article_id: f30d1324bc3796457e64
source_content_hash: 0fe42a9b184afde9ebbbac3c55bbee58e3802caeb7257baa486b160491046f38
source_summary_hash: 65ec6e4107a39e2574c79587b8bfa966fc81521f28cef3999ab00bff5a5b76aa
generated_at: '2026-12-13T12:41:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The key design principle behind the Claude Agent SDK is to give your
  agents a computer
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:48+00:00'
  input_hash: b1dc9231acca83357c25683c65df17124d71274ce61ece286368071e84b47f02
---

# Building agents with the Claude Agent SDK

Anthropic's official article announces that the Claude Code SDK has been renamed the Claude Agent SDK, with the core design principle of giving agents a computer (terminal, file read/write, bash) so they can work like a programmer. Using an email agent as an example, it explains the agentic loop: gathering context (agentic search, subagents, compaction), taking action (tools, code generation, MCP integration), and verifying work (rules, visual feedback, LLM as judge), plus advice on testing and improving agents.

## Practical use

Developers can follow the article's agentic loop framework to design their own agents: start with agentic search rather than semantic search, use subagents for parallelism with isolated context, achieve self-verification through rules and screenshot feedback, and improve tools and build evaluation sets based on failure cases.

## Evidence and limitations

The content is official best practices and example scenario descriptions; the email agent and similar examples are design illustrations rather than measured results. Efficiency and reliability claims reflect official experience sharing without independent evaluation data.

[Source](https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk)
