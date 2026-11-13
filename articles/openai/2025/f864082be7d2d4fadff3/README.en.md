# PaperBench: Evaluating AI Agents' Ability to Replicate Machine Learning Research from Scratch

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/2f58f1a6581af9d99432422dccf3cf61f5c263377c1e4550e7333c4a22d7184d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-04-07

PaperBench uses 20 ICML 2024 Spotlight and Oral papers, requiring agents to understand each paper, write code from scratch, and run experiments without consulting the authors' code or other replications; researchers and original authors jointly developed hierarchical rubrics with 8,316 leaf nodes covering implementation, execution, and result matching, with submissions rerun in fresh environments and scores aggregated by weight to measure fulfillment of requirements rather than the proportion of papers fully replicated. In the main experiments, using one A10 GPU and up to 12 hours, Claude 3.5 Sonnet scored 21.0% with BasicAgent and o1 scored 13.2%; switching to IterativeAgent, which discouraged early termination and encouraged incremental progress, raised o1 to 24.4% but lowered Claude to 16.1%, showing substantial framework dependence, while models generally performed better at writing code than integrating, running, and validating experiments. On a three-paper subset, humans' best of three attempts per paper reached 41.4% after 48 hours, above o1's 26.6% with a 36-hour budget; the automated o3-mini judge achieved an F1 of 0.83 on JudgeEval but still made errors, and the code-only Code-Dev version could not replace full replication evaluation.

## Practical use

The benchmark offers a reference for evaluating research agents through author-approved hierarchical criteria that capture partial progress, independent reruns that distinguish code implementation from actual experimental results, and JudgeEval checks of automated judging quality. Framework comparisons help identify bottlenecks in premature termination, sustained task progress, and experiment integration.

## Evidence and limitations

The dataset contains only 20 selected papers and excludes cases such as multi-machine training and new human data collection, so it does not represent all research activity; model results are historical baselines for particular frameworks and resources, while human comparisons cover only a small subset, use best-of-three attempts and different time budgets, and include some A100 runs. Public code may cause training contamination, automated judges are stochastic and fallible, and Code-Dev correlates weakly with the full evaluation, so code scores cannot be treated as experimental replication success rates.

[Source](https://arxiv.org/pdf/2504.01848)
