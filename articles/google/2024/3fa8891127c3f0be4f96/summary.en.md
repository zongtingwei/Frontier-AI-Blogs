---
article_id: 3fa8891127c3f0be4f96
source_content_hash: 6f539017b126367ed65af1fc72d07a4faf99293fe07df66dcae605a07fca3234
source_summary_hash: 533cbe9d4a66bdb2085421e3d7dd8f7fa2b27bd1333d2be6e15d262f5daf68f4
generated_at: '2026-11-16T12:45:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: you can now use the Chat API to promote space members to space managers
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:02+00:00'
  input_hash: f55823fdf7f1589928f35010af974c05332fb79c60def804ea42b025629a2bb9
---

# Promote Space Members to Managers with the Google Chat API

The blog introduces enhanced membership management in the Google Chat API: developers can now promote a space member to a space manager. This builds on earlier API support for creating spaces, memberships, and group chats, and was made available to all Google Workspace customers. Administrators can still restrict access to Google Chat data through Admin Console controls, while developers can follow the membership-update documentation.

## Practical use

Organizations can automate space-role changes and manage member promotions through an API, which is useful for applications that maintain collaboration-space permissions programmatically.

## Evidence and limitations

The blog does not specify detailed role permissions, bulk-operation limits, or measured business effects. Although the feature was available, access remained subject to administrator API-control settings.

[Source](https://workspaceupdates.googleblog.com/2024/04/update-user-membership-in-space-google-chat-api.html)
