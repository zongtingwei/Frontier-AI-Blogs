---
article_id: 55da04f42e321f995dad
source_content_hash: f34a02755a21fcd83e59a38595a6be46839f8d73484305325056b7a3e0463134
source_summary_hash: cf9f006f4b05b0e01945c9e8d730400a9dbae15b285a222039c0c53316cb243d
generated_at: '2026-11-13T10:49:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: with the same reasoning effort, while using 30% fewer thinking tokens.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: b3ae3364e9488aafe9928ea8c5643db75111b3772f80497edecac9e1c3312ae7
---

# Building more with GPT-5.1-Codex-Max

OpenAI introduced GPT-5.1-Codex-Max, which works across multiple windows via natively trained context compaction, supporting large refactors, debugging, and long-running agentic tasks; it was available in Codex at the time with API access pending. OpenAI reported that on SWE-bench Verified at medium reasoning effort it outperformed the previous model at the same effort while using 30% fewer thinking tokens, with internal evaluations observing tasks running over 24 hours. The article also emphasizes sandboxing, safety monitoring, and human review.

## Practical use

A reference for model selection on long-horizon coding tasks, comparing inference costs, and designing review workflows, explaining how context compaction mitigates window-length limits.

## Evidence and limitations

Benchmark and long-run results are official evaluations and don't guarantee success on any given project; the employee PR-growth statistic reflects internal adoption and cannot be attributed to a single model. The article also explicitly states it cannot replace human code review.

[Source](https://openai.com/index/gpt-5-1-codex-max)
