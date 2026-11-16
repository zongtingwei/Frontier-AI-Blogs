---
article_id: 5ae45daa761f587b9bac
source_content_hash: 1361b3b62eaa4c3c00e3ebf5a0c049f2ee687b49da138fc8e818e04adb5223c6
source_summary_hash: 5340667d6e031a72c73304e69abc87a3d9b938baebbcfe20c2b4de6eec43f117
generated_at: '2026-11-16T11:42:43+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This functionality is now generally available to all Workspace developers
  and admins
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:43+00:00'
  input_hash: aa81db8d790fd7c61324839628154a4060a128bfa1ed5d08d4b88a4b73e2e2cc
---

# Google Chat API Data Import Is Generally Available

Google Workspace developers and administrators can now use the Google Chat API to import data from other messaging platforms into Google Chat. Import-mode spaces support messages, attachments, reactions, memberships, and spaces as REST resources, can preserve historical creation times, remain hidden from end users, and suppress notifications during the import. Historical memberships must be imported while the space is in import mode; other source-platform memberships must be created afterward.

## Practical use

During a migration to Google Chat, teams can import historical messages and related resources in a controlled workflow while preserving time context and reducing user disruption. Developers can build migration apps and administrators can plan a transition from another platform.

## Evidence and limitations

Members must be users in the same domain, and only SpaceType.SPACE is supported. Historical memberships cannot be added after import mode ends, while other source memberships must be created afterward. The post describes the API workflow and availability, not an independent evaluation of migration completeness or outcomes.

[Source](https://workspaceupdates.googleblog.com/2024/03/import-data-from-other-messaging-platforms-with-google-chat-api.html)
