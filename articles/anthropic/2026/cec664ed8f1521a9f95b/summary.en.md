---
article_id: cec664ed8f1521a9f95b
source_content_hash: 53218b5373b39f4137caac14d4330b60f63b534e5c62fd4cc405e9747352759b
source_summary_hash: 62908b99ecbc7db184a5af13c06466d155697a472329e772c139c55471766cb4
generated_at: '2026-12-22T05:58:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Thinking can't be turned off on Claude Sonnet 5.6, which is a breaking
  change
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:48+00:00'
  input_hash: 5d731feebae50e1b7a5401fa9073b1516881dc1d6fa9d93cf977e610f1340a76
---

# Thinking is always on in Claude Sonnet 5.6

The official changelog states that Claude Sonnet 5.6 cannot disable Thinking, a breaking change compared to Sonnet 5.5. Requests setting thinking.type to between_tools will return a 400 error, so applications should switch to adaptive—where Claude decides how much to reason—before migrating to Sonnet 5.6. Thinking is billed as output tokens, and output_config.effort can be set to a lower effort level to reduce usage.

## Practical use

Helps developers using the between_tools setting identify the breaking change and adjust API parameters before migrating to Sonnet 5.6, avoiding request errors; also explains cost control via effort levels for thinking token consumption.

## Evidence and limitations

The content is from the version's changelog and covers only Sonnet 5.6's thinking behavior and migration requirements; no quantitative data is given on the actual effects of effort levels or adaptive mode.

[Source](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)
