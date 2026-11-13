---
article_id: f9f61bb291c6103ba55c
source_content_hash: 0cb5c3566ec113676b45116417d3485b74163120a99b0ae3eed83ca8b7b1cae3
source_summary_hash: 7eb218b2905ebab1f89c72e3dc07a14979b77b7e2e2d77934b9292bfb7e1bb89
generated_at: '2026-11-13T10:49:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Context rot is the observation that model performance degrades as context
  grows
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 8c9c0420c7b59b60798274fa7c0b55e6044d29a792346893a6e12b1c3e2941ea
---

# Using Claude Code: session management and 1M context

Centered on Claude Code's then-current 1M-token context window, the article explains performance degradation as context grows and why compaction summaries can lose information. It compares continuing sessions, rewinding, clearing, compacting, and subagents by task state: new tasks usually warrant a fresh session, wrong directions can be rewound and retried, long tasks can be compacted proactively with clear focus, and exploratory work needing only final conclusions can be delegated to subagents with independent contexts.

## Practical use

Offers a directly applicable session-decision framework for daily coding, helping preserve useful file information, reduce interference from failed attempts, and plan compaction and task handoffs.

## Evidence and limitations

The 1M context does not eliminate performance degradation and compaction still loses information; the advice comes mainly from official usage experience, with no quantified quality or cost comparison of the management options.

[Source](https://claude.com/resources/articles/using-claude-code-session-management-and-1m-context)
