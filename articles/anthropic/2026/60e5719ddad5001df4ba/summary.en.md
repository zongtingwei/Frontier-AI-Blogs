---
article_id: 60e5719ddad5001df4ba
source_content_hash: c208a5b13d654c58b767cb0ae3a82fe6307eb232e7ad6f976c36329a5b4ee56a
source_summary_hash: 1d34978eb292c736d846b18e62a28a0d205e1ac1b322db097e2e4a7f18b448c7
generated_at: '2026-11-13T10:45:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Under the hood, each thread is a Claude Code cloud session working
  on its own branch
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:09+00:00'
  input_hash: e50a9c94e064f3aa4ea9d65d43b8810de25bac1821c56f107494319aac1c0202
---

# Projects redesigned: from folder to conversation

The article describes the newly redesigned Projects in Claude Code, then in limited testing: users set goals and connect repositories or materials, and an orchestrator splits tasks, dispatches parallel threads, reviews outputs, and aggregates results, with users able to intervene throughout. Each thread runs in its own Claude Code cloud session, branch, and repository copy, accumulating context via shared memory, while a library stores files and artifacts. The article notes that multiple threads may consume usage faster and overlapping code still needs merge-conflict handling.

## Practical use

Provides organizational reference for cross-repository migration, parallel performance work, and long-running development tasks, and helps evaluate the arrangement of shared context, thread isolation, and human review.

## Evidence and limitations

At announcement, testing was limited to eligible Pro and Max users; local execution and broader plan support were future plans, and no success-rate or efficiency comparison benchmarks are provided.

[Source](https://claude.com/resources/articles/projects-redesigned)
