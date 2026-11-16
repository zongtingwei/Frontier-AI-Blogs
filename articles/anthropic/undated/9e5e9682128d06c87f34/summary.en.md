---
article_id: 9e5e9682128d06c87f34
source_content_hash: 9187d3ce14d9c66a317b315440e6eb805da1e1a2e431fd87212acc68aa552464
source_summary_hash: 17b7dfabe3a8cbe0c80a0bd1d759066151b64e36d7793510b52499cbcfd34e61
generated_at: '2026-11-16T06:38:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Anthropic engineers on average ship 8x as much code per quarter as
  they did from 2021-2025
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:38:45+00:00'
  input_hash: 59e47a93ff7d73c4b8d5e82cef0c0cdfda62b28a8679a094db5c7996bee782ca
---

# When AI Builds Itself: Anthropic's Evidence on Recursive Self-Improvement

An analysis from the Anthropic Institute reviewing internal and external evidence of AI accelerating AI development. Externally, METR finds the length of tasks models can complete independently doubling roughly every four months, with SWE-bench and CORE-Bench both saturated within two years. Internally, as of May 2026, over 80% of code merged into Anthropic's codebase was written by Claude, and per-engineer daily merged code in Q2 2026 was 8x the 2024 level; in fixed-goal model-training speedup tests, Claude rose from roughly 3x acceleration (Opus 4, May 2025) to roughly 52x (Mythos Preview, April 2026). The piece notes humans still dominate problem selection and research judgment, and outlines three scenarios, including full recursive self-improvement and slowdown or pause scenarios that would require globally verifiable coordination mechanisms.

## Practical use

Useful as a reference for Anthropic's self-reported AI-assisted R&D efficiency data, public benchmark trends, and its assessment of recursive self-improvement risk, relevant to discussions of AI R&D automation, governance, and pause-coordination mechanisms.

## Evidence and limitations

The 8x code figure is a line-count statistic the authors acknowledge may overstate true efficiency; the 4x productivity output is a subjective employee estimate and may be inflated. The training-speedup multiples depend on headroom in the starting code and do not reflect real training acceleration; automated research agent results have not fully transferred to production-scale models; and all data are Anthropic self-reported, with measurement and judge bias in evaluating research judgment.

[Source](https://www.anthropic.com/institute/recursive-self-improvement)
