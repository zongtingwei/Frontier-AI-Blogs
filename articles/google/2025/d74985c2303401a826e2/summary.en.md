---
article_id: d74985c2303401a826e2
source_content_hash: fc894c8ce57299f496020849a2b07e1316c24ee4aa10638c445bd7b1c1bcbf08
source_summary_hash: 960dde3fd1783c9cf1257a0b5be1a52c35e30e02c5e0306a57f0560f293cba20
generated_at: '2026-11-16T11:35:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This content can be migrated separately or simultaneously with email
  content.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:54+00:00'
  input_hash: e9bd8b6e12835660a7139dd03d9f5e8a48030e89c5708cd60c2a2892dad85c34
---

# Google Workspace expands Exchange Online email and calendar migration

The blog announced general availability of the data migration service for moving email from Microsoft Exchange Online to Gmail through the Admin console, including delta migrations that bring over new emails without duplicating previously migrated content. It also introduced an open beta for migrating users' calendars and events to Google Calendar, either separately or alongside email, and increased the number of users that could be migrated at a time to 250.

## Practical use

This supports planning phased migrations from Exchange Online to Workspace and using delta migrations to capture emails received after the initial migration.

## Evidence and limitations

Email migration was generally available at the time, while calendar migration remained in open beta, so they should not be treated as equally mature. The source required Workspace super admin and Microsoft Teams Entra Administrator roles and limited availability to the listed Workspace editions; it provided no measured migration speed, success rate, or data-integrity results.

[Source](https://workspaceupdates.googleblog.com/2025/06/migrate-email-calendar-content-from-microsoft-exchange-online-to-google-workspace.html)
