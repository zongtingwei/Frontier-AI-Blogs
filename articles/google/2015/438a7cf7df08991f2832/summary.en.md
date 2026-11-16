---
article_id: 438a7cf7df08991f2832
source_content_hash: 422b4b96a34c5b47319cc34c90d5e997e69248dd187a165f4af51532ebc7a18c
source_summary_hash: 6507e853fcf1e0ab6c8e192b1c1f140c74c544b2dbf4a4fd4a0b643712688376
generated_at: '2026-11-16T12:54:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This change will not impact any current retention settings
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:33+00:00'
  input_hash: 3a92805a2372417b17c1eb76cb5f578887698c00ac970b3856d317ffbcb381b3
---

# How Google Apps Vault admins set new retention rules

The blog describes two choices when creating a new Google Apps Vault retention rule: expunge only messages deleted by employees during the coverage period, or expunge messages even when they remain in users’ mailboxes. Existing rules were not affected. The second choice could remove messages employees expected to keep; with a 365-day default retention period and no custom rules or holds, Vault would delete every message in the domain older than one year.

## Practical use

It helps administrators define the deletion scope of new retention policies and assess the compliance and business-retention impact of applying a rule to all mailbox messages.

## Evidence and limitations

The description reflects Vault behavior documented in 2015. The example depends on having no custom rules or holds, so it does not establish deletion scope for other configurations.

[Source](https://workspaceupdates.googleblog.com/2015/07/changing-how-google-apps-admins-set-new.html)
