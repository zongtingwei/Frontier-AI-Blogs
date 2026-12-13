---
article_id: 9e0e781f7a66e30fcb68
source_content_hash: 011b1160c87d07a42cc5b8b5ae86e432788aa2c7581e4f34ceb64677fb35cecc
source_summary_hash: b2624a4697c934f2d23b9f483fae6a5acf8906110df5001a5fe17fea40e4ca5c
generated_at: '2026-12-13T12:41:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Dynamic workflows execute a javascript file with a few special functions
  that help spawn
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:13+00:00'
  input_hash: bcd662cf273c4a376059828744ee86cafe96daa2f05f5b944923e2cc6ee7ec3f
---

# A harness for every task: dynamic workflows in Claude Code

The blog introduces dynamic workflows in Claude Code: Claude can write and execute a JavaScript file on the fly, using special functions to spawn and coordinate subagents with independent context windows, with selectable models, optional separate worktrees, and resumability after interruption. The author argues the default single-context harness fails on long tasks through lazy completion, self-preference bias, and goal drift, and that workflows mitigate these via isolation and adversarial verification; common patterns covered include classification routing, fan-out synthesis, adversarial verification, tournaments, and iterative generation, with examples like debugging, ticket triage, resume ranking, and deep research. Anthropic notes token consumption is significantly higher, so workflows suit complex, high-value tasks.

## Practical use

Helps users judge when a dynamic workflow is worth creating for a Claude Code task, how to guide Claude with trigger words and detailed prompts, and how to store workflows in ~/.claude/workflows or share them via skills for reuse.

## Evidence and limitations

Dynamic workflows are a newly launched feature and best practices are still evolving; Anthropic acknowledges not every task needs one and token usage can rise substantially. Cases such as Bun's rewrite from Zig to Rust come from external developers, and the post offers no systematic evaluation data.

[Source](https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
