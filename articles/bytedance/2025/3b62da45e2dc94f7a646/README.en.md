# Seed-OSS-36B Open-Sourced with Long Context and Adjustable Thinking Budgets

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-21

Released under Apache-2.0, Seed-OSS-36B was trained on 12T tokens, natively supports contexts up to 512K, targets reasoning, agentic, and general tasks, and lets users adjust reasoning length. The Base version uses synthetic instruction data in pretraining, while Base-woSyn omits it. The official blog says synthetic data improves most benchmarks and that Instruct approaches or reaches the best results among similarly sized open-source models in mathematics, code, reasoning, agentic tasks, and long-text processing.

## Practical use

The paired base models support research into how synthetic instruction data in pretraining affects post-training. Adjustable thinking budgets and native long context can help manage inference costs and support experiments on tool use, issue resolution, and long documents.

## Evidence and limitations

The capability claims are official release-time evaluations. Scores appear in images, and the text does not list benchmark values, comparison models, or testing costs. Claims of practical low cost and best-in-class performance among similarly sized models cannot be generalized to every hardware setup, task, or later model.

[Source](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)
