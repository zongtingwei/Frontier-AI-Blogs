---
article_id: 2ea96f8271d901b6c57c
source_content_hash: 07d8e46ca76c4a0b125c05a3ae441569f02dabf0948992b8467e83b6f9440800
source_summary_hash: 99de66e1ab7c177b9409afbe47971e66e363a43307294e552c008de12632b5ea
generated_at: '2026-12-04T12:16:30+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: can now use your own connectors, like your calendar, your drive
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:30+00:00'
  input_hash: d20a987ed1b849983eabb2cf09ac473d7ab21614e8fb498d39e2927fd63c334d
---

# Claude Tag Supports Personal Connectors in Channels

Claude Tag (beta) could use a requester's own connectors, such as their calendar, drive, or CRM accounts, for requests made in a Slack channel, and nobody else could use them. It asked the requester the first time a connector was needed and then used it in the thread; rollout began on Team plans, with Enterprise to follow.

## Practical use

This lets channel requests draw on the requester's work data while giving teams a choice of response-review controls.

## Evidence and limitations

Users could review each response before posting or use auto mode, which held responses flagged by its sensitive-content check for review. Anything Claude posted was visible to everyone in the channel, and scheduled routines continued using connectors attached to the channel by an admin.

[Source](https://claude.com/changelog/claude-tag-personal-connectors)
