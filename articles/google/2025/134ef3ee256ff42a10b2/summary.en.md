---
article_id: 134ef3ee256ff42a10b2
source_content_hash: 197cae25520195297b018f94023681f299deb4043e57e2a3603a9d97426e510f
source_summary_hash: 8b7758179ffdc44ee98beb030136d1bc25dc6f8d8f99454bb90c147ead80cdc1
generated_at: '2026-11-16T11:38:38+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Every time a user opens a conversation and reads one or more unread
  messages, an event will be logged.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:38+00:00'
  input_hash: a8f4defdb85bf6fea55456bbdec13d1bc9b29354a2973232c01de795b06e6f27
---

# Google Chat expands usage reporting APIs and audit log fields

The blog introduced Google Chat support for customerUsageReports.get and userUsageReports.get through the Admin SDK Reports API, enabling usage data to feed custom dashboards; most metrics supported 1-, 7-, and 28-day periods. Audit logs and the Security Investigation Tool gained four fields—conversation ownership, conversation type, message type, and attachment status—and a “Conversation Read” event logged when a user opened a conversation and read at least one unread message. The new reporting API metrics were available to all Workspace customers at the time.

## Practical use

Administrators and developers can use this information to build Chat usage reports and add audit context through conversation ownership, message formats, and read events.

## Evidence and limitations

The supplied text did not include the referenced metrics table, so the complete metric list could not be verified. The Security Investigation Tool was limited to Enterprise Standard/Plus, Education Standard/Plus, Enterprise Essentials Plus, Frontline Standard, and Cloud Identity Premium customers.

[Source](https://workspaceupdates.googleblog.com/2025/02/chat-usage-analytics-updates.html)
