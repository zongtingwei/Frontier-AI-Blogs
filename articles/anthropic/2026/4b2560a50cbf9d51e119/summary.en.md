---
article_id: 4b2560a50cbf9d51e119
source_content_hash: 31518f33fe770e81397d58ccbf130c96f415d7c17158b30b19037b10b7497dde
source_summary_hash: 33a920aad4866619e65b193bb7c9fb19aadb91f179d1de41913f5b24e9de8be4
generated_at: '2026-12-09T00:50:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude reads every top-level message in the group DM and may reply
  without a mention.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:50:55+00:00'
  input_hash: bb2c9229ef5b9e722bee20db2c1f1a5be882429970df96c4794a15e500a1262a
---

# Claude Tag now works in group DMs

Claude Tag now supports Slack group DMs: add Claude as a member when creating the group chat, then mention @Claude to make requests. Claude reads all top-level messages in the group DM and may reply without being mentioned. Costs are billed to the organization rather than individual seats, and the feature is in beta for Team and Enterprise plans.

## Practical use

Lets Team and Enterprise users share and use Claude among a small group in a group DM without creating a separate channel; setup details are in the official docs.

## Evidence and limitations

Claude Tag is still in beta and limited to Team and Enterprise plans; in group DMs Claude may reply without a mention, and costs are charged to the organization's account.

[Source](https://claude.com/changelog/claude-tag-group-dms)
