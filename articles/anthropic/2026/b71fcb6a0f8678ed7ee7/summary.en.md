---
article_id: b71fcb6a0f8678ed7ee7
source_content_hash: ff548c1ab75ec5348207e40776959b2746e569eee10c3e6de49b5910deeefff5
source_summary_hash: d75c7dde7243ff8d853355e0946e34056eaa5426cecdff880da9fac718d5ce18
generated_at: '2026-11-13T10:47:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The judge must be able to evaluate both the original code and the target
  code on equal terms.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: f82b7bf83ad8b73ae3d19ea18ad13c3e26b8803beefbc766d9f540def99e2cd2
---

# How Anthropic runs large-scale code migrations with Claude Code

Using Bun's migration from Zig to Rust and an internal tool's migration from Python to TypeScript as examples, the article presents a six-step migration process with Claude Code: rules and dependency graph, stress testing, translation, compilation, running, and behavioral comparison. The core method is a rule-correction and verification loop, combined with parallel agents, adversarial review, and a mechanical task queue. Officially, the Bun migration produced a million lines of code in under two weeks, passed all existing tests before merge, but 19 regressions appeared after merge and were fixed.

## Practical use

Useful for planning a verification framework for language migrations, especially cross-language behavioral comparison, verifier fault testing, rules for tracing repeated errors, and centralized builds to control cost.

## Evidence and limitations

It is an internal engineering case and does not guarantee the same speed or quality for other codebases; Bun's API-priced consumption was about $165,000, and about 4% of the Rust code remains in unsafe blocks. The companion toolkit is a generic template, not the full process actually used in the case.

[Source](https://claude.com/resources/articles/ai-code-migration)
