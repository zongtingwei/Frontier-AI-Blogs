---
article_id: 0354adfa0ff9923ff8f8
source_content_hash: e8c9978b7083bc8996356485ce4d1148dceb087b9fff3b6bc21e1d18137e77ea
source_summary_hash: ccba6f53ca7cfbd0b208c7771d3bd0473833e3ece46c0290d59984c00cb61887
generated_at: '2026-11-13T10:48:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The best way to do this is static content first, dynamic content last.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: bab713827fc1954c2d87e3ce3782841e4bbd37f90d32b2bd1605cd0a5dfb6778
---

# Lessons from building Claude Code: Prompt caching is everything

The article summarizes how Claude Code designs agents around prefix-matching caches: static system prompts and tools first, project and session content next, dynamic messages last, avoiding timestamps or tool ordering/definition changes that break the cache. The team passes state by appending messages, keeps tool definitions stable with lazy-loaded full descriptions, and lets compaction requests reuse the parent session prefix to reduce recomputation, while stressing monitoring of cache hit rates, reserving compaction headroom, and noting caches cannot be reused across models.

## Practical use

Useful for debugging cost and latency issues in long-session agents, with directly actionable patterns for prompt ordering, tool management, model switching, and context compaction.

## Evidence and limitations

This is engineering experience from Claude Code and related APIs, without cost or latency comparisons under unified test conditions. Whether switching models is more expensive depends on existing context and cache state, so the examples should not be generalized.

[Source](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything)
