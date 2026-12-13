---
article_id: 04629862061b7f47b444
source_content_hash: 8a599d205120a73af2cb24caad1bb142bcd4d5e99380c9dca12958a867eb8cd0
source_summary_hash: 092c4e15c62cdc83264e721f3ab40a1842649c73d4954519f714962cc296482b
generated_at: '2026-12-13T12:42:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Problems that typically take 10-15 minutes of manual scanning now resolve
  3x as quickly.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:59+00:00'
  input_hash: b91f1b339320d5a86399aca765b928a4f77c6d9a2ecae1dbbe4df2c07fa09747
---

# How Anthropic Teams Use Claude Code

This post describes how various Anthropic teams use Claude Code internally. Engineering teams use it for codebase navigation, unit tests, code review, and debugging production issues—for example, the Security Engineering team reports incident triage is now 3x faster, and Data Infrastructure used it to diagnose Kubernetes pod scheduling failures. Non-technical teams also apply it: Legal built a phone extension prototype, Marketing generated ad copy variants at scale via a Figma plugin, and data scientists built React visualization apps without knowing TypeScript.

## Practical use

The concrete cases offer templates for designing agentic coding workflows, such as integrating documentation via CLAUDE.md and MCP, automating PR comments with GitHub Actions, test-driven development practices, and letting non-engineers build tools by describing problems in natural language.

## Evidence and limitations

The content consists of Anthropic employees' self-reported internal experiences and efficiency figures (e.g., 3x faster triage, 80% less research time) with no independent verification. It reflects product capabilities at publication time, so some usages and results may have changed.

[Source](https://claude.com/resources/articles/how-anthropic-teams-use-claude-code)
