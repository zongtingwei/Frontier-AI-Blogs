# Multi-SWE-bench: A Technical Report on a Multilingual Benchmark for Issue Resolving

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/4de921d8d88a016762ad1680ec8f5b24381c8c69442e96a4265a50f1bce31d92.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-04-03

ByteDance's Seed team built Multi-SWE-bench, a multilingual issue-resolving benchmark covering Java, TypeScript, JavaScript, Go, Rust, C, and C++, with 1,632 high-quality instances selected from 2,456 candidates through double annotation and cross-review by 68 annotators. The pipeline has five stages: repository filtering (500+ stars, actively maintained), PR crawling, Docker environment construction, filtering based on full test-suite logs under three patch configurations, and manual verification. They evaluated 9 frontier models using three adapted methods (Agentless, SWE-agent, and OpenHands) with Resolved Rate as the main metric; models perform best on Python (e.g., Claude-3.7-Sonnet at 52.2% under OpenHands) but generalize poorly across languages, with TS/JS weakest. Difficulty, patch length (resolution drops sharply beyond 600 tokens), and number of files touched (multi-file changes significantly lower resolution) are key factors. The report also releases the initial Multi-SWE-RL dataset of 4,723 containerized instances for reinforcement learning training.

## Practical use

Useful for understanding the real difficulty distribution of multilingual repository-level issue resolving and the current limits of LLM agents, informing benchmark selection, cross-language agent design, or RL training data construction. The data pipeline is open-sourced with troubleshooting notes on common engineering issues (e.g., inconsistent test logs, binary artifacts blocking git apply).

## Evidence and limitations

The evaluation covers 9 models and three multilingually adapted methods as of before April 2025, and the adaptation itself may introduce performance bias. The Multi-SWE-RL dataset is not manually verified; 77.1% of Multi-SWE-bench is medium difficulty or above, so it is not directly comparable to SWE-bench Verified, and results reflect benchmark performance rather than production settings.

[Source](https://arxiv.org/pdf/2504.02605)
