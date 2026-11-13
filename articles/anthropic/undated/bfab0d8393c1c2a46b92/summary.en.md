---
article_id: bfab0d8393c1c2a46b92
source_content_hash: 7f84a1ea4e80a19d7b173faf33792008f3b0a30828bbc8f26e5164d0d4e49d7f
source_summary_hash: 963af43c40cd046dd4aef622eae0499ec127c371cc6dfcb4555fdadbc48eeef9
generated_at: '2026-11-13T10:51:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: measuring how much human work remained after AI completed its portion
  of a task.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:02+00:00'
  input_hash: ecf41cb7378c4439666054fa3ca737602b863f5bb0092008b6a5b95835c4c792
---

# Sett scales gaming ad production with Claude

Sett uses Opus 4.5 for planning, creative coding, and orchestration of interactive playable ads, calling specialized diffusion models for other tasks. The company tracks remaining human work after AI output as a "Last Mile" metric and reports finishing work dropping from about a week to 75 minutes, still requiring human QA and polish; connecting ad performance to player behavior and more autonomous user acquisition are future directions.

## Practical use

Provides an evaluation approach for creative production agents: measuring the human revision needed after AI output, and incorporating task decomposition, specialized model calls, and quality checks into the workflow.

## Evidence and limitations

The source is inconsistent about whether the 75 minutes refers to total production or final-stage time, so it should not be read as an end-to-end no-human cycle; campaign performance evidence comes from a small number of customer cases.

[Source](https://claude.com/customers/sett)
