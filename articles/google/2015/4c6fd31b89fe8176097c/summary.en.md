---
article_id: 4c6fd31b89fe8176097c
source_content_hash: eb9acc029175718030537a1542f9eddbfadf1ceee8b8de5c5723a7ca4a5a9ffc
source_summary_hash: 7b5d273392cfd1c7fc23741720f4c10d01c465aba976db8242f045729a3c8479
generated_at: '2026-11-16T12:55:56+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Calls to these APIs and any features in your application that depend
  on them
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:55:56+00:00'
  input_hash: 56d7b68160dffe2ffb580c0712a28ccbf13fa4e17ce4569596fc734d5cfcb1c7
---

# Deprecated Google Apps Admin APIs to Be Discontinued

Google announced that deprecated Google Apps Admin APIs would be discontinued on April 20, 2015, after which calls and application features depending on them would stop working. The post recommended moving authorization to OAuth2 and noted that ClientLogin, AuthSub, and OpenID 2.0 were also scheduled to shut down on that date. Gmail API became the replacement for Email Migration API v1 and v2, while v2 was scheduled for shutdown on November 1, 2015.

## Practical use

Developers could inventory affected domain-management, Drive, Calendar, and email-migration integrations and plan API and authorization migrations.

## Evidence and limitations

The source does not provide a complete discontinued-to-replacement API table. Dates and migration paths reflected the official plan at that time and required consultation of the migration guide.

[Source](https://workspaceupdates.googleblog.com/2015/03/final-reminder-deprecated-google-apps.html)
