---
article_id: c8b94e6d325e1dc9a043
source_content_hash: 17918f8098a1a1a7f8ae1dcc3f47c65464482797f21769d359b5b78c623b663d
source_summary_hash: 2d90c264cffc956a195f8417a47c7e7446e7a4c9ef7e182d44705dad2653ee88
generated_at: '2026-11-13T10:45:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: There are three changes that make long-running, context-heavy sessions
  more cost effective
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: 03d1959f06daaa201ba3498d1fd32307fdfbae464147d829dab7c439931fe053
---

# Coding sessions are longer and use more context. Claude Opus 5.5 is built with that in mind.

Based on aggregated Claude Code usage data, the article notes developer sessions increasingly rely on long-running execution and heavy context, with per-request context growing 2.6x over six months. Anthropic estimates Opus 5.5 saves roughly 40% versus Opus 5 on typical token-billed workloads, due to lower input/output prices, lower cache-read prices, improved cache reuse, and fewer turns needed for some complex tasks; it recommends verifying gains via cache hit share and real task costs.

## Practical use

Provides a concrete decomposition method for coding-agent cost analysis: check token prices, cache hits, context size, and turns-to-task-completion separately.

## Evidence and limitations

The savings estimate is official, and Zeta Labs' results are a specific customer observation. Simple tasks may not need fewer turns, faster output does not mean fewer tokens, and the ~40% figure should not be applied to all codebases or subscription plans.

[Source](https://claude.com/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context)
