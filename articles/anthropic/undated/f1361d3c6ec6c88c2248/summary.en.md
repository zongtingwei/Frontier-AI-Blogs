---
article_id: f1361d3c6ec6c88c2248
source_content_hash: 247749bb4d8148b2b2707bc2b1674a3211fdb3ae6e930ee0d962bbad2c7509d5
source_summary_hash: d4d21c9aa5c0f6b8d20b3c84a76847aa3e49b5f6fa52d716f1ae4e0c07d6a7b1
generated_at: '2026-11-13T10:51:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Across all tasks and models, the longer models spend reasoning and
  taking actions,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 5d0f8933982d706c056ebbf463d12d5824cf34d0a859fbe7251872c83dda948f
---

# The Hot Mess of AI: How Does Misalignment Scale with Model Intelligence and Task Complexity?

Using bias–variance decomposition to separate systematic from inconsistent errors, the study examines reasoning, coding, safety evaluations, and synthetic optimization tasks, finding that the longer the reasoning or action sequence, the larger the variance share of errors. Greater model capability usually lowers total error but does not guarantee the remaining errors are more consistent; models extending their own reasoning differ from those with actively raised reasoning budgets. The authors recommend monitoring unreliable behavior on long tasks alongside training objective specification and reward-hacking risks.

## Practical use

Provides an analytical framework for safety evaluations separating error frequency from error composition, useful for studying long-horizon agent stability and comparing the role of multi-sample aggregation.

## Evidence and limitations

The decomposition requires clear answers, unit tests, or objective functions, making open-ended goals and hidden intent hard to measure. Current experiments cannot prove that future capable AI will never systematically pursue wrong objectives.

[Source](https://alignment.anthropic.com/2026/hot-mess-of-ai)
