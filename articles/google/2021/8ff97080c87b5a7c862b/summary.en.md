---
article_id: 8ff97080c87b5a7c862b
source_content_hash: 02791fb6fbf7fc086c8c3bc910e2e12731d68eb004f12b5c7c6a5e6c3a47f3ff
source_summary_hash: c8a7f214caf55c029a5b1026830b74bb657187d1430fa58b3fe92df5f72e6c0c
generated_at: '2026-11-16T12:41:13+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Trusted domains for Chat allows you to limit external chat to only
  users in domains
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:14+00:00'
  input_hash: 4a0b1e4e56d70a0e5ee0ff9f82f4667fe3d135d7315486607e8390703c951884
---

# Google Chat can limit external messaging to trusted domains

The blog introduces Trusted domains for Chat, allowing admins to restrict organizational external chat to specified trusted domains or apply different policies to different organizational units. Only domain-managed accounts in those domains are trusted; consumer accounts verified by email are not trusted.

## Practical use

It helps administrators control external chat by organization or organizational unit while allowing communication with required outside collaborators and reducing unwanted external chats.

## Evidence and limitations

Admins enable the feature in Chat settings, and end users have no separate setting. The blog does not describe detailed matching, exceptions, or audit behavior. Rollout began gradually on August 18, 2021, for the listed Workspace editions and G Suite Basic and Business.

[Source](https://workspaceupdates.googleblog.com/2021/08/limit-external-messaging-to-trusted.html)
