---
article_id: f864082be7d2d4fadff3
source_content_hash: efd3967f1c70a19711d33183be0006323e5f415ad43ddfdad8dad52c94a5ade9
source_summary_hash: 67ac935fdd1245a71e2f28a24496f7af389beb3f94a37805787ee64da97f82fe
generated_at: '2026-11-13T15:45:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Each rubric is collaboratively developed with one of the original authors
  of the paper
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 016a8d0bc6d3a25f153a4202ae3d77e7c9eb756d8d161b498b0a39af3af4292c
---

# PaperBench: Evaluating AI Agents' Ability to Replicate Machine Learning Research from Scratch

PaperBench uses 20 ICML 2024 Spotlight and Oral papers, requiring agents to understand each paper, write code from scratch, and run experiments without consulting the authors' code or other replications; researchers and original authors jointly developed hierarchical rubrics with 8,316 leaf nodes covering implementation, execution, and result matching, with submissions rerun in fresh environments and scores aggregated by weight to measure fulfillment of requirements rather than the proportion of papers fully replicated. In the main experiments, using one A10 GPU and up to 12 hours, Claude 3.5 Sonnet scored 21.0% with BasicAgent and o1 scored 13.2%; switching to IterativeAgent, which discouraged early termination and encouraged incremental progress, raised o1 to 24.4% but lowered Claude to 16.1%, showing substantial framework dependence, while models generally performed better at writing code than integrating, running, and validating experiments. On a three-paper subset, humans' best of three attempts per paper reached 41.4% after 48 hours, above o1's 26.6% with a 36-hour budget; the automated o3-mini judge achieved an F1 of 0.83 on JudgeEval but still made errors, and the code-only Code-Dev version could not replace full replication evaluation.

## Practical use

The benchmark offers a reference for evaluating research agents through author-approved hierarchical criteria that capture partial progress, independent reruns that distinguish code implementation from actual experimental results, and JudgeEval checks of automated judging quality. Framework comparisons help identify bottlenecks in premature termination, sustained task progress, and experiment integration.

## Evidence and limitations

The dataset contains only 20 selected papers and excludes cases such as multi-machine training and new human data collection, so it does not represent all research activity; model results are historical baselines for particular frameworks and resources, while human comparisons cover only a small subset, use best-of-three attempts and different time budgets, and include some A100 runs. Public code may cause training contamination, automated judges are stochastic and fallible, and Code-Dev correlates weakly with the full evaluation, so code scores cannot be treated as experimental replication success rates.

[Source](https://arxiv.org/pdf/2504.01848)
