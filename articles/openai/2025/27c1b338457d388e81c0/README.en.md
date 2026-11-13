# MLE-bench: Evaluating Machine Learning Agents' End-to-End Engineering Capabilities

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/1dab9a33edeab25ea359c4d6857d03512ccd47ed5782631031cfe8dcbebe7988.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-02-26

MLE-bench adapts 75 Kaggle competitions into an offline machine learning engineering benchmark with task descriptions, data, and local scoring code, new train–test splits for most tasks, and medal thresholds from historical private leaderboards; agents must prepare data, train models, debug, and submit predictions, with the main experiments allowing 24 hours and one A10 GPU per run while comparing language models and agent frameworks. In the main results, o1-preview with AIDE's solution-tree search achieved an average medal rate of 16.9%, versus 8.7% for GPT-4o with AIDE, 0.8% for GPT-4o with MLAB, and 4.4% with OpenHands; allowing eight attempts raised the share of competitions where o1-preview earned at least one medal to 34.1%, extending GPT-4o runs to 100 hours raised its medal rate to 11.8%, and additional GPUs showed no clear benefit. Trajectory analysis found frequent failures to produce valid submissions, premature termination, and disregard for resource limits; code similarity checks, log reviews, competition-familiarity analysis, and rewritten descriptions revealed no plagiarism or rule violations in the medal-winning submissions examined and no evidence that memorization systematically inflated GPT-4o's scores, but could not exclude subtler contamination or establish comprehensive research capability or superiority to humans under matched conditions.

## Practical use

The benchmark can compare models and agent frameworks across data processing, training, debugging, and experimental iteration, and provides empirical guidance on retries, runtime, and hardware budgets. Public benchmark code, scoring methods, and failure trajectories also support reproducible evaluation and improvements to submission validation, resource management, and solution selection.

## Evidence and limitations

The tasks have predefined goals, relatively clean data, and fixed metrics, excluding research-question formulation and data or metric design; revised data splits, rewritten scoring code, and differences in the technology available at different times limit direct comparisons with historical competitors, while contamination experiments focused mainly on GPT-4o and code similarity checks struggle to detect reuse of high-level strategies. Multi-attempt metrics are not single-attempt success rates, and running the full main evaluation with one seed requires a budget of 1,800 GPU-hours plus substantial model-call costs.

[Source](https://arxiv.org/pdf/2410.07095)
