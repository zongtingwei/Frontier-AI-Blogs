---
article_id: 679a6df9f788a238df09
source_content_hash: a30bb0e206185e3edd919bc1922bb273e9ee4d74f40700e803c4d3cbc6d19ff4
source_summary_hash: 855c9bee6e6ff0bc03fbbb7813163956526834542a441323a94b389a67d1c4ff
generated_at: '2026-12-23T01:40:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Neither Anthropic personnel nor your cloud provider's personnel can
  access your inputs and outputs.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:48+00:00'
  input_hash: ec8f73fd7e085b272f24ca1cdf9558079089862df8a8cec94adf2c55e6c78d24
---

# Claude Opus 5.6 and data retention

The official announcement states that data retention policies are unchanged for Claude Free, Pro, Max, and Ultra plans and Claude Code. Enterprise customers using Opus 5.6 on the Claude Platform or related cloud platforms can enable Zero Data Retention (ZDR): customers encrypt and store data themselves, Anthropic's automated systems monitor for abuse, and neither Anthropic nor cloud provider personnel can access inputs or outputs. Self-serve platform customers' data is retained by default for 30 days by Anthropic or the cloud provider before deletion, with limited exceptions; companies without accounts can apply for ZDR via the Verification Portal.

## Practical use

Helps enterprise customers understand Opus 5.6 data storage options and compliance paths: they can confirm their plan's policy is unchanged, understand EFS's encryption and monitoring mechanisms, and learn the ZDR application channel and the 30-day default retention period.

## Evidence and limitations

EFS is recommended but not required for Opus 5.6; the 30-day retention has limited exceptions whose details require checking the linked support documentation. The announcement was updated December 22 and reflects the official wording at that time.

[Source](https://claude.com/changelog/claude-opus-5-6-data-retention)
