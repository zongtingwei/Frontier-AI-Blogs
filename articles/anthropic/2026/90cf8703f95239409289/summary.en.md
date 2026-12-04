---
article_id: 90cf8703f95239409289
source_content_hash: 18f5adf8f0015598c8d1655e428e697c8ba56baa7cf3e9327c839b55ffbf37b9
source_summary_hash: c2d25ee004630a9165857a26b27e9fe284b936608841a4cb1b394940ccc250d4
generated_at: '2026-12-04T12:16:46+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Set maxEffortLevel at the top level of your settings or per model under
  modelSettings
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:46+00:00'
  input_hash: a11ae9887602d2c85cfaa7a68a92595b88747a00aeca4eab4c21caa30cfccd8f
---

# Admins Can Cap Effort Levels in Claude Code

The post announced that admins could cap effort levels in Claude Code to keep spending predictable. They could set `maxEffortLevel` at the top level of settings or per model under `modelSettings`. The cap applied across every provider, including Amazon Bedrock, Google Cloud, and Microsoft Foundry, while users could still choose a lower level.

## Practical use

It gives organizations a global or per-model spending-control ceiling while preserving users' ability to select less effort.

## Evidence and limitations

The setting established a maximum rather than a fixed effort level; the post supplied no savings estimates or evidence about quality differences between levels.

[Source](https://claude.com/changelog/claude-code-max-effort-level)
