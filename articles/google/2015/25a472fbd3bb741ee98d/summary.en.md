---
article_id: 25a472fbd3bb741ee98d
source_content_hash: 0ef26217621588beb1b007f6e6f8c3b2d4df6752c0855dfa06fe26edd973c981
source_summary_hash: 54e1c5771f2ef2f521405c779417ffeee8401b407baabb816c47de0da36f9a83
generated_at: '2026-11-16T12:44:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Migrates email using the Gmail API
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:14+00:00'
  input_hash: d4bf3189af141048b0cc931eee5901481bc38b4194c8d8e7d67972c96ddaa0f7
---

# Updated version of Google Apps Migration for Microsoft Outlook (GAMMO)

The blog announces an updated GAMMO: support for Click-To-Run editions of Outlook 2013 and 2016 and Windows 10, email migration via the Gmail API, new Service Account authentication for command-line migration, and removal of deprecated 2-legged OAuth options. Fixes include exponential-backoff retries, empty folders migrated as labels, Deleted Items correctly moved to Trash, and graceful migration cancellation.

## Practical use

Helps admins decide whether to upgrade GAMMO for newer Outlook and Windows 10 support and understand the new command-line authentication flow.

## Evidence and limitations

Admin-facing; rolled out fully at the time (1-3 days). Historical version information, not a statement of current availability.

[Source](https://workspaceupdates.googleblog.com/2015/10/updated-version-of-google-apps.html)
