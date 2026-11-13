---
article_id: 27c1b338457d388e81c0
source_content_hash: b1ab109cf5ea68dbfaced2a03dc00b7a93975f245dee5cf7758f48197816a28f
source_summary_hash: ad37ec04ddca21320a3eda264e5f0e28f1ceb1d70ac1e776a6eccd02c5b82e21
generated_at: '2026-11-13T15:45:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: All three agents failed to effectively factor in compute and time limitations
  to their strategies.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 4d39c58e349178678207f6b0e5b0a43a6b4ed5a68a7f138a5961b974da7ece55
---

# MLE-bench: Evaluating Machine Learning Agents' End-to-End Engineering Capabilities

MLE-bench adapts 75 Kaggle competitions into an offline machine learning engineering benchmark with task descriptions, data, and local scoring code, new train–test splits for most tasks, and medal thresholds from historical private leaderboards; agents must prepare data, train models, debug, and submit predictions, with the main experiments allowing 24 hours and one A10 GPU per run while comparing language models and agent frameworks. In the main results, o1-preview with AIDE's solution-tree search achieved an average medal rate of 16.9%, versus 8.7% for GPT-4o with AIDE, 0.8% for GPT-4o with MLAB, and 4.4% with OpenHands; allowing eight attempts raised the share of competitions where o1-preview earned at least one medal to 34.1%, extending GPT-4o runs to 100 hours raised its medal rate to 11.8%, and additional GPUs showed no clear benefit. Trajectory analysis found frequent failures to produce valid submissions, premature termination, and disregard for resource limits; code similarity checks, log reviews, competition-familiarity analysis, and rewritten descriptions revealed no plagiarism or rule violations in the medal-winning submissions examined and no evidence that memorization systematically inflated GPT-4o's scores, but could not exclude subtler contamination or establish comprehensive research capability or superiority to humans under matched conditions.

## Practical use

The benchmark can compare models and agent frameworks across data processing, training, debugging, and experimental iteration, and provides empirical guidance on retries, runtime, and hardware budgets. Public benchmark code, scoring methods, and failure trajectories also support reproducible evaluation and improvements to submission validation, resource management, and solution selection.

## Evidence and limitations

The tasks have predefined goals, relatively clean data, and fixed metrics, excluding research-question formulation and data or metric design; revised data splits, rewritten scoring code, and differences in the technology available at different times limit direct comparisons with historical competitors, while contamination experiments focused mainly on GPT-4o and code similarity checks struggle to detect reuse of high-level strategies. Multi-attempt metrics are not single-attempt success rates, and running the full main evaluation with one seed requires a budget of 1,800 GPU-hours plus substantial model-call costs.

[Source](https://arxiv.org/pdf/2410.07095)
