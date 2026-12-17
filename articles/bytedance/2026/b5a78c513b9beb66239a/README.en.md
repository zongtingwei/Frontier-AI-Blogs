# EdgeBench: Long-Horizon Environment Learning and an Empirical Scaling Pattern

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-07

EdgeBench evaluates agents' ability to learn continuously from environmental feedback using 134 realistic tasks across six domains. Each task supports at least 12 hours of operation, and 51 tasks plus the full evaluation framework were open-sourced. Approximately 38,000 interaction hours showed that aggregate performance followed a log-sigmoid curve with mean R² of 0.998. A separate two-hour evaluation on 18 tasks with similar initial performance, covering models released from September 2025 to May 2026, reported learning speed approaching a doubling every three months among then-frontier models.

## Practical use

Researchers can distinguish one-shot problem solving from feedback absorption and strategy revision, and use the open tasks and framework to study learning curves in long-horizon, open-ended environments.

## Evidence and limitations

The close fit describes averaged empirical results across repeated runs of 134 tasks; it does not establish that every task or environment follows the same law. The doubling trend is limited by the 18 selected tasks, two-hour window, and tested model generations, and should not be directly extrapolated.

[Source](https://seed.bytedance.com/en/blog/edgebench-measuring-real-world-environment-learning-and-discovering-a-new-scaling-law)
