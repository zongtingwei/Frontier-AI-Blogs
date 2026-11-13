---
article_id: 9e0e781f7a66e30fcb68
source_content_hash: c792af9d215e9c03a193f9ab4c57d1686aa8117932d67eab43f24d350dbe16fc
source_summary_hash: 5d2c8cf2ed98e1378681cfb3ae9953a41346780c3c53bc77dce98d90f936d1e5
generated_at: '2026-11-13T10:47:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Creating a workflow helps combat these by orchestrating separate Claude
  subagents with their own context windows
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 0a787c0d6b20c89f55953d8e584035e44754a4d8122cf8c764406c929cb4eaeb
---

# A harness for every task: dynamic workflows in Claude Code

The article covers Claude Code's dynamic workflows introduced at the time: the model writes JavaScript to orchestrate subagents, choosing models, independent contexts, and worktree isolation per task. The author catalogs patterns such as classification routing, parallel split-and-aggregate, adversarial verification, candidate filtering, and loop exploration, applied to debugging, research, migrations, and triage, to mitigate premature termination, self-preference, and goal drift. The piece stresses coordination cost and token overhead, recommending use for complex, high-value tasks.

## Practical use

Provides reusable patterns for multi-agent workflow design, especially separating execution from independent verification, and setting stop conditions, resource budgets, and permission isolation for repeated tasks.

## Evidence and limitations

The content is mainly the author's preliminary practical experience, with best practices still emerging; no systematic controlled evaluation is given, so multi-agent setups cannot be assumed generally superior to single agents or guaranteed to cut costs.

[Source](https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
