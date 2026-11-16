---
article_id: e54a453cd98e83ffd978
source_content_hash: 56d07bf8a6d8075c3578a2428633221375f1fb492eda1478019c27c1560380b6
source_summary_hash: 32071196b3f5959ac2cae6a9d18697b306813fb23abeb22edbc1230304704aac
generated_at: '2026-11-16T12:59:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Version 3.2.25 of the Google Apps Connector for Blackberry Enterprise
  Server is now available for download
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:59:16+00:00'
  input_hash: 12d2eb186f435b341f980e235e84300c93fe7eb98a59b3176028d33278590fbf
---

# Updated Google Apps Connector for BlackBerry Enterprise Server

The blog announces version 3.2.25 of the Google Apps Connector for BlackBerry Enterprise Server, adding support for Gmail’s “Send As” functionality on BlackBerry devices using the connector. To enable it, users must download the newest version and create a DWORD key named SendAsEnabled with value 1 under HKCU\Software\Google\Google Apps Sync\EmailSync. The blog also states that support for BlackBerry Enterprise Server 4.1.7 MR 3 would end on July 2 and recommends planning an upgrade to 5.0.2.

## Practical use

Useful for Google Apps administrators who need users to specify a Gmail “Send As” username on BlackBerry devices and need to plan the stated server upgrade.

## Evidence and limitations

The source does not describe security effects, device compatibility, failure handling, or actual upgrade outcomes. The July 2 support end notice gives no year and applies only to the historical versions described in the blog.

[Source](https://workspaceupdates.googleblog.com/2011/05/updated-version-of-google-apps_10.html)
