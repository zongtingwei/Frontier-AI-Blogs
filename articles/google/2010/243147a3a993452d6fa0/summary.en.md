---
article_id: 243147a3a993452d6fa0
source_content_hash: 42d8bf12b49b50664db07f3f0203b4557249f8dcfcdc57809ad852b4d1df77e7
source_summary_hash: a57af6e21ad812e0e430bba47ee687326313b54ee90e80b2663cd591bd482a07
generated_at: '2026-11-16T13:00:43+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Default https access for all Gmail accounts is currently being rolled
  out
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:00:44+00:00'
  input_hash: d70e59d53615aad25d6189897c81d13c43df91b3fcd2b22249af23c2a475d018
---

# HTTPS Becomes the Default for Gmail Accounts

Google was rolling out default HTTPS access for Gmail accounts in Google Apps domains that had not already forced SSL. Administrators on Premier and Education Editions could force SSL for all users in Gmail, Calendar, Docs, and Sites through the Control Panel. If the option was not enabled, users could still disable always using HTTPS in Gmail Settings.

## Practical use

Administrators can choose domain-wide SSL enforcement, while users can understand how the default HTTPS behavior interacts with individual settings.

## Evidence and limitations

The change affects only domains that had not already forced SSL. The blog describes the rollout rules at that time, and whether users can disable HTTPS depends on the administrator setting and edition.

[Source](https://workspaceupdates.googleblog.com/2010/01/default-https-access-for-gmail-accounts.html)
