---
article_id: 155f49d4486d95880da1
source_content_hash: 66efeacff223e17006a014c7bee8cfe2a90dede3a2b90b69db380bf7944c96a5
source_summary_hash: 0d314eeb1f5d6c9696c23f2c2a97f8095edfb2356b8726319f04cccf28bc2329
generated_at: '2026-11-13T10:45:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Two models with the same cost per token can cost very different amounts
  on the same task.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: a9be2053883aa8328ce84f68ec99dabddc2783e5603911e1448c4e5a6c2341ec
---

# What a task costs on Opus 5.5

The article breaks down the cost of a single Claude Code task by interaction turns, cache reads, output and thinking tokens, and model choice. At then-current API pricing, Opus 5.5 cost $4, $20, and $0.20 per million input, output, and cache-read tokens respectively; the official estimate of roughly 40% lower cost for typical workloads combines price and usage. The author recommends reducing retries via verification steps, appropriate reasoning effort, and context management, and comparing real tasks with /usage.

## Practical use

Provides a method for evaluating cost per task rather than per-token price alone, with usage checkpoints to locate waste from cache misses, excess output, and repeated execution.

## Evidence and limitations

Most figures are example calculations, some explicitly excluding cache writes; the 40% figure is not a uniform price cut, prompt-optimization results come from one internal benchmark, and subscription usage estimates are not the same as billing.

[Source](https://claude.dev/blog/what-a-task-costs-on-opus-5-5)
