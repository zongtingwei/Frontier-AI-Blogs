---
article_id: 6b793cd704ffa36cc33e
source_content_hash: 95d1ab7f4053faf6c1a3746dd5a0280cd459629d62abcc971d616a93f4136dee
source_summary_hash: 64d4882019cb0d06ece9aa84f110010ba4626897e4284960ddf20f7a70d61d0b
generated_at: '2026-11-16T12:48:03+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re making two changes to “knocking”
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:03+00:00'
  input_hash: b73924df8ee1b011d28e9382503a3280904486bc4d135f1af1442dbe7e30bcc7
---

# Google Meet can block repeated knocking and rejoining

The blog describes two changes to Google Meet knocking requests: after a moderator rejects the same participant twice, that participant cannot knock again during the current meeting; a participant who is ejected cannot rejoin or knock to request rejoining, even if they are in-domain or on the calendar invite. If the ejection was mistaken, the moderator can manually invite the person through the people panel.

## Practical use

Useful for reducing repeated knocking and rejoining disruptions in education meetings while preserving a manual invitation path for correcting mistaken removals.

## Evidence and limitations

At the time, the feature was limited to G Suite for Education and G Suite Enterprise for Education, enabled by default, and had no administrator control. The rules applied to the existing meeting only.

[Source](https://workspaceupdates.googleblog.com/2020/08/block-google-meet-participants-from.html)
