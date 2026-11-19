---
article_id: 13dfc58a917cd0543351
source_content_hash: df397a078e1cb476402f6819bfdc3926d3da5f399a0932348e7e22c354153dba
source_summary_hash: 3e65149bf189b786ecc47c66d61ce7b20214a9318cd20fb9ad874c353ef23c3b
generated_at: '2026-11-19T05:51:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "we evaluate a series of state-of-the-art models using three represen-\n\
  \                                        tative methods (Agentless, SWE-agent, and\
  \ OpenHands)"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:52:19+00:00'
  input_hash: 930b7d358fb69817e155b66fcaca887552f601283fe27171c055bf55c07b3807
---

# Multi-SWE-bench: A Technical Report on a Multilingual Benchmark for Issue Resolving

ByteDance's Seed team built Multi-SWE-bench, a multilingual issue-resolving benchmark covering Java, TypeScript, JavaScript, Go, Rust, C, and C++, with 1,632 high-quality instances selected from 2,456 candidates through double annotation and cross-review by 68 annotators. The pipeline has five stages: repository filtering (500+ stars, actively maintained), PR crawling, Docker environment construction, filtering based on full test-suite logs under three patch configurations, and manual verification. They evaluated 9 frontier models using three adapted methods (Agentless, SWE-agent, and OpenHands) with Resolved Rate as the main metric; models perform best on Python (e.g., Claude-3.7-Sonnet at 52.2% under OpenHands) but generalize poorly across languages, with TS/JS weakest. Difficulty, patch length (resolution drops sharply beyond 600 tokens), and number of files touched (multi-file changes significantly lower resolution) are key factors. The report also releases the initial Multi-SWE-RL dataset of 4,723 containerized instances for reinforcement learning training.

## Practical use

Useful for understanding the real difficulty distribution of multilingual repository-level issue resolving and the current limits of LLM agents, informing benchmark selection, cross-language agent design, or RL training data construction. The data pipeline is open-sourced with troubleshooting notes on common engineering issues (e.g., inconsistent test logs, binary artifacts blocking git apply).

## Evidence and limitations

The evaluation covers 9 models and three multilingually adapted methods as of before April 2025, and the adaptation itself may introduce performance bias. The Multi-SWE-RL dataset is not manually verified; 77.1% of Multi-SWE-bench is medium difficulty or above, so it is not directly comparable to SWE-bench Verified, and results reflect benchmark performance rather than production settings.

[Source](https://arxiv.org/pdf/2504.02605)
