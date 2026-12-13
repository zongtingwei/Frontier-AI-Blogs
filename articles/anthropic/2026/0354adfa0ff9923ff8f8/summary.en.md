---
article_id: 0354adfa0ff9923ff8f8
source_content_hash: 5fc3cf2728ff68fbd300cd5adbfdba3e3068a9e76ed8dfa833f8023ed68de899
source_summary_hash: 7ddb438a1226d31924be6c2909f4697e0fb813e3606f9b0d4e62e907ce9b78d2
generated_at: '2026-12-13T12:41:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Prompt caching works by prefix matching—the API caches everything from
  the start of the request
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:13+00:00'
  input_hash: f182b2eab50ddd21e7ef5533fc8a6e32704e2985acba98ac78184af733ad8a5a
---

# Lessons from building Claude Code: Prompt caching is everything

The Claude Code team describes how they built their harness around prompt caching: ordering prompt content from static to dynamic (static system prompt and tools, CLAUDE.md, session context, conversation messages) to maximize prefix hits; delivering updates via system-reminder appended to the next message instead of modifying the system prompt; and keeping the tool set stable using EnterPlanMode/ExitPlanMode tools and defer_loading stubs. Compaction reuses the parent session's system prompt, tool definitions, and history, appending only the compaction prompt as a new user message to hit the cached prefix.

## Practical use

Offers concrete cache-optimization patterns for developers building long-running agents: prefix-ordering principles, avoiding mid-session model or tool changes, using subagents for model switching, and treating cache hit rate as a monitoring metric (the team handles cache invalidations as incidents). It notes these patterns are built into the API's compaction feature.

## Evidence and limitations

The lessons come from Claude Code's practice on the Anthropic API and its prefix-matching caching mechanism; cache hit and cost claims are team-reported with no specific figures given, and product/docs availability should be checked against official documentation.

[Source](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything)
