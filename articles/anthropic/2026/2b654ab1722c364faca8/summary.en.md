---
article_id: 2b654ab1722c364faca8
source_content_hash: dc634fc4cfa06e9ac025ef02095499253a7bc9af2d3b7ebf4e4b981aa24dfac4
source_summary_hash: 431a8c28443a22d893bd56d4c87e8d67f23b181d9e0998651fb5744c23a42bc9
generated_at: '2026-12-13T12:45:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The subagent does the doc-searching in its own context, follows detailed
  instructions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:27+00:00'
  input_hash: 16826459ace33613c61d028928fb3a1b1dcf2a118e2b9d7fc8299ac0aa18d9e2
---

# Seeing like an agent: how we design tools in Claude Code

Anthropic's Claude Code team designs agent tools starting from the model's own capabilities, using examples such as AskUserQuestion, TodoWrite, Task, Grep, and Agent Skills to explain when tools are added, replaced, or removed. The post notes that as models like Opus 4.5 improve, tools that once helped the model can become constraints and require ongoing re-evaluation. It also covers progressive disclosure and a Claude Code Guide subagent that searches documentation in its own context, keeping the main agent's context clean.

## Practical use

Gives developers building agents concrete tool design lessons: when to offer one general tool instead of several specialized ones, how to iterate on tools by reading model output, how to extend capability via progressive disclosure without adding tools, and a warning to revisit old tool assumptions as models upgrade.

## Evidence and limitations

The content is the Anthropic team's own experience from developing Claude Code; claims about tool effectiveness, such as Claude tending to call a tool or producing good output, are team-reported observations without independent evaluation. The authors acknowledge the Claude Code Guide approach still has shortcomings, such as Claude sometimes confusing configuration questions.

[Source](https://claude.dev/blog/seeing-like-an-agent)
