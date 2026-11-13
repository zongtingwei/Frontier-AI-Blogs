---
article_id: ddd2460e2a3b9981672c
source_content_hash: 6476c82dc3c9cf3c5602d12e9510fd2baf2efae27945206c8bc4e73ce01e742e
source_summary_hash: 143b0b5c2b87bba442e6e95da3f5c8a00f0b8294ccf663c4d1934128198fb735
generated_at: '2026-11-13T10:55:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Humans define objectives and supervise outcomes, while agents plan
  work, write code, test changes, and open pull requests.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:14+00:00'
  input_hash: 05a193a3fafff25554b1dacb25fd105302d20bf92bf7fd2b1c85ecc1868cbd73
---

# Warp's big bet on building open source with GPT-5.5

The article describes Warp's Open Agentic Development effort following the open-sourcing of its terminal client: humans define objectives and supervise outcomes, while agents plan work, write code, test changes, and open pull requests. Its Oz platform coordinates local and cloud tasks, using persistent memory, context compression, and subagents to support long-running work. The company's internal evaluations claim GPT-5.5 uses 30% fewer tokens per agentic coding task than GPT-5.4, and it reports that roughly 90% of internal pull requests are co-created by agents.

## Practical use

Offers an architectural reference for long-running multi-agent engineering systems, covering shared memory, environment reproduction, centralized monitoring, evaluation, and human review.

## Evidence and limitations

The token savings come from internal evaluations, with no disclosure of task distribution or quality-equivalence conditions. Pull-request participation rates do not equal independent completion rates, and the article explicitly describes the open-source collaboration model as an early experiment.

[Source](https://openai.com/index/warp)
