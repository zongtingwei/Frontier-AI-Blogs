---
article_id: fa72fc1a67da706e0122
source_content_hash: 310868a638eb4f2f02f2bd7fb94d40a4ef5dda4aec903c0815971b7ae25d2c64
source_summary_hash: c2c08106e094dd613ff9957c3b8fc7d141d578e99546f6493c315bfac4849b70
generated_at: '2026-12-04T12:16:36+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Access bundles attached to a channel keep applying once it becomes
  a Slack Connect channel.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:36+00:00'
  input_hash: 51284574537ab5ba70c64a5c382fe011ff9b0bfebd08b5003d8b23aecdcb142e
---

# Claude Tag supports Slack Connect channels

The blog explains that an Owner or Claude Tag admin could then allow Claude to respond in Slack Connect channels shared with another organization. The capability is off by default, and access bundles attached to a channel continue to apply after it becomes a Slack Connect channel. When a connector action requires approval, Claude posts a private Allow once / Deny card in the thread, while others only see that it is waiting. Claude also reads Slack's transcript of a voice clip when Slack provides one.

## Practical use

This enables Claude in cross-organization channels on demand while preserving access controls and handling connector actions through private approval cards.

## Evidence and limitations

Slack Connect support is off by default and must be enabled by an Owner or admin. Voice-content reading depends on Slack providing a transcript; the original does not explain behavior when none is available.

[Source](https://claude.com/changelog/claude-tag-slack-connect)
