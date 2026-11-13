---
article_id: a8b8c31de898145e14c8
source_content_hash: d43539a3e409b39099c66ef684a8d2da79ab73f9090ef33a49c15523927123bf
source_summary_hash: 8d6783214aad427fef4be30701cb18951f4ecab0ccd414ccde54a64c4c12b973
generated_at: '2026-11-13T10:45:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The outer harness examines the trajectory when a task is left unfinished
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:11+00:00'
  input_hash: 5ab57ecc49a735cb3c98231a86dda267fba7a3c54c5d0303c731cb4bf651fd65
---

# How Third Moment Research runs 10,000 agents for 36+ hours

The article describes how Third Moment Research uses the GPT-6 family and Codex to run 10,000 concurrent agents on research lasting 36 to 48 hours, mining behavioral traces for weaknesses and generating synthetic scenarios to improve agents. Its quantitative research environment uses an outer harness to handle unfinished tasks and a Daybreak test environment to probe escape risks. The company reports that one caching and memory layout optimization cut strategy backtesting from about three hours to three to five minutes, reducing agent polling and context waste.

## Practical use

A useful case for designing long-running research agents, covering task environment encapsulation, trajectory diagnostics, handling of unfinished tasks, and prioritizing tool-latency optimization to save context.

## Evidence and limitations

Concurrency scale, efficiency, and research improvements are mainly company-reported without independent replication. Historical backtests and baseline system improvements do not equal live trading profits, and scaling to hundreds of thousands of collaborating sub-agents remains planned.

[Source](https://openai.com/index/third-moment-research)
