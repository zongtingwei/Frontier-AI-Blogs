---
article_id: 1c14759126e516b36ed1
source_content_hash: 9921cedf16724178c509a4ccba9e87d861340b0e16bf7418060b1f96332941e3
source_summary_hash: 6605b055b0e8da2cadc40adb77219c62ca419eab548160b07d13521b32cda25c
generated_at: '2026-11-13T10:41:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a classifier evaluates each action and blocks ones that look potentially
  harmful.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: 9ce7aca57891b5a0148419fd9226c90960a0bb5548ecf9dc90facbacadfd8d93
---

# Running auto mode in production

Using cases from Nuro, Gusto, and Garner Health, the article describes auto mode, then the default in Claude Code, which evaluates each agent action, blocks potentially harmful operations, and reduces interruptions from manual approvals. Teams use it for overnight research iterations, cross-repository tasks, and standardized development workflows while keeping dangerous-command blocks, controlled agent permissions, telemetry, and human verification of sensitive operations. Officially, continuous working time between interruptions reached nine times that of the previous default mode.

## Practical use

It is a reference for enterprises deploying coding agents that run autonomously for longer periods, emphasizing clear evaluation metrics, standardized workflows, permission boundaries, and human checks on high-impact operations.

## Evidence and limitations

Results rest on vendor evaluations and customer interviews; nine times the continuous working time is not nine times the productivity. A block occurring does not prove the block was accurate, and safety in these cases also relied on additional controls, so it cannot be attributed to auto mode alone.

[Source](https://claude.com/resources/articles/auto-mode-in-production)
