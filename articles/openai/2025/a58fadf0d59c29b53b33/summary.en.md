---
article_id: a58fadf0d59c29b53b33
source_content_hash: 00007e55840db276666fbbc65d97930dcffbca413b5d731480aa093ecc3a44bb
source_summary_hash: 31845e4f19f47f69c8e60f3bd0ecf036f0714a764a94a18f7f48780e444a3ce3
generated_at: '2026-11-13T10:56:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a benchmark evaluating the ability of AI agents to replicate state-of-the-art
  AI research.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:10+00:00'
  input_hash: e4e88ef3383a5d21a981d1226cfcd22fe86fe4b384812ab33e21bff033882b8b
---

# PaperBench: Evaluating AI agents' ability to replicate AI research

PaperBench requires agents to replicate 20 ICML 2024 Spotlight and Oral papers from scratch, including understanding contributions, developing code, and running experiments. Hierarchical rubrics were developed with the papers' authors, yielding 8,316 independently gradable subtasks, plus an automatic grading model and a benchmark for evaluating it. In official tests, Claude 3.5 Sonnet (New) with an open-source execution framework achieved an average replication score of 21.0%, not exceeding the human baseline that was tested on some tasks.

## Practical use

Provides a task framework for evaluating research agents from paper comprehension to experiment execution; the hierarchical rubric helps pinpoint specific capability gaps in the replication pipeline.

## Evidence and limitations

The 21.0% is an average replication score, not the share of papers fully replicated; the human comparison covered only some tasks, and the short write-up omits grader error, resource budgets, and detailed experimental settings.

[Source](https://openai.com/index/paperbench)
