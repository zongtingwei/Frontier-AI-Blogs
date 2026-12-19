---
article_id: 55da04f42e321f995dad
source_content_hash: fd76e55297615ac6751d77d895637249e776cedd251baee119d89a2e2da8690d
source_summary_hash: 57686fdb259e8dba9a7a540943e1df3974bd5e3ce94721b0fe59ffe8eefd1159
generated_at: '2026-12-19T06:35:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: available in Codex today. GPT‑5.1‑Codex‑Max is built on an update to
  our foundational reasoning model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:09+00:00'
  input_hash: 0e0a48c907c718cf77ab1878e78d6e466e7a78bc05785da5d271bb27a2ae8c28
---

# Building more with GPT-5.1-Codex-Max

OpenAI released GPT-5.1-Codex-Max, an agentic coding model designed for long-horizon, complex coding tasks and the first natively trained to work across multiple context windows via compaction, handling millions of tokens in a single task for project-scale refactoring, deep debugging, and multi-hour agent loops. On SWE-bench Verified it scores 77.9% at the xhigh setting versus 73.7% for GPT-5.1-Codex at high, and the medium setting outperforms GPT-5.1-Codex at the same level while using 30% fewer thinking tokens. It is available in Codex's CLI, IDE extension, cloud, and code review, and replaces GPT-5.1-Codex as the default model.

## Practical use

Useful for deciding whether to upgrade Codex workflows: compaction helps long refactors and multi-hour agent tasks avoid context overflow; medium suits daily tasks to cut token cost, while xhigh suits latency-insensitive hard problems. The blog provides benchmark data (SWE-bench Verified, SWE-Lancer IC SWE, Terminal-Bench 2.0) as selection guidance.

## Evidence and limitations

The model is recommended only for agentic coding in Codex or Codex-like environments, not general use; benchmarks ran with compaction and Extra High reasoning, and Terminal-Bench 2.0 used Codex CLI with the Laude Institute Harbor harness. API access was not yet open (ChatGPT Plus, Pro, Business, Edu, Enterprise only); the 95% weekly internal engineer usage and 70% PR growth figures are OpenAI self-reported; OpenAI says its cyber capabilities are below High under the Preparedness Framework.

[Source](https://openai.com/index/gpt-5-1-codex-max)
