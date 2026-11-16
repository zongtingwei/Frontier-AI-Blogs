---
article_id: 6c7524a1d5c73d822942
source_content_hash: 8d65d96a2f59a7a357a6b01f84a8784b3fed34148d4e5596d8a87fb13e89b577
source_summary_hash: 19ee18b80916e5fbf54737c86ad35689ba1a38eac80782f8b846be84cca94e96
generated_at: '2026-11-16T11:35:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Those events will have a client type of “API” and an actor application
  name
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:29+00:00'
  input_hash: 8c527e835001d72b2343d0cf0313d12f592354315bbd347c91aa492aa9143cfc
---

# Gmail logs expand audit-tool and API access and record Gemini message access

The blog introduced three Gmail log updates: when Gmail was enabled, logs previously restricted to the Security investigation tool became available in the audit and investigation tool, and the Admin SDK Reports API provided programmatic access. When the Gemini app or Gemini for Workspace accessed messages on a user's behalf, a “message content accessed” event would be triggered with client type “API” and actor application name “Gemini or Gemini for Workspace”. The first two changes were available at publication, while the third would roll out gradually over the following weeks.

## Practical use

Helps administrators incorporate Gmail logs into automated audits and use event fields to trace Gemini access to messages on users' behalf, supporting security incident investigations.

## Evidence and limitations

Availability was restricted to Google Workspace customers with audit-log-eligible licenses, with no end-user setting. The post did not specify log retention, completeness of coverage, or detection effectiveness; an access record alone does not establish a security incident.

[Source](https://workspaceupdates.googleblog.com/2025/09/updates-to-gmail-log-events.html)
