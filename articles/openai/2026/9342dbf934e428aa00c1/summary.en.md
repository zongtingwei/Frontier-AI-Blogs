---
article_id: 9342dbf934e428aa00c1
source_content_hash: 8d004c92cfea886fcedd74b5cefe27342521f00001638f905f96e54b1138599f
source_summary_hash: 68e9899f90a862edb470124ddaf2eca4a0981e5e39026fab48eb2f0b90aa4307
generated_at: '2026-11-20T00:37:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: tracked more than 1,700 investigations and root caused over 600 cases
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-20T00:38:15+00:00'
  input_hash: dcae47327750fe44365d65111fba6efb40928ef61ab06b357b2f56e6dec499d7
---

# How OpenAI's Performance Factory keeps ChatGPT fast

OpenAI describes its Performance Factory, a cloud-based system using Codex agents to automatically triage and fix ChatGPT performance regressions. Its first Regression Workflow opens a task when a performance alert fires, has an agent locate the root cause, propose a fix PR, and verify after deployment that baseline is restored; OpenAI reports that in its first three months it tracked over 1,700 investigations and root-caused over 600 cases. The system consists of four parts—a task tracker, a dispatch loop, a cloud Codex API, and event subscriptions—and uses adversarial review sessions to double-check diagnoses and fixes.

## Practical use

Shows a staged evolution path for automating performance engineering with agent workflows (from manual tools to skill wrapping to end-to-end automation), plus workflow orchestration design and backtest evaluation based on historical incidents—directly useful for building similar agent-based ops pipelines.

## Evidence and limitations

The figures (1,700 investigations, 600 root causes, 70% root-cause accuracy) are self-reported by OpenAI and not independently verified. Fixes still require engineer review and merge, and metrics like fix quality and root-cause accuracy are early-stage results that may not generalize to other scenarios.

[Source](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast)
