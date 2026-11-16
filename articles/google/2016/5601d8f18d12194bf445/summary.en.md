---
article_id: 5601d8f18d12194bf445
source_content_hash: d6e9a8bab1c6ecc8f79bf3eee3d500a8898eb0511e5fd62181c8b5e6830afcb1
source_summary_hash: ea7e85d1eb64d4e7147b5aa95a3c0e0dbf2fdbd8386b141eb04d243f65b9f09f
generated_at: '2026-11-16T12:44:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we will now also enforce it in [Google CardDAV API]
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:22+00:00'
  input_hash: 2f29df09e41654e4b2a52d033baa07c0d5202a71e006db0f661e54eabb1c4892
---

# External Directory Sharing Setting to Cover CardDAV and Contacts API v3

This blog announced that starting September 26, 2016, Google would extend the recently launched External Directory Sharing Admin console setting to the Google CardDAV API and Google Contacts API v3, which was already enforced in the Google People API. When the setting is “Only public data,” these APIs will no longer return domain data or return 403 forbidden errors; affected use cases include the iOS Mail and Contacts Global Address List, related Apps Scripts, and third-party Marketplace apps. Gmail, Drive, and Calendar apps on iOS, Google Apps Sync for Microsoft Outlook, Google Sync, and the Admin SDK are not affected.

## Practical use

Helps Google Apps admins assess the impact of the directory-sharing policy change on clients using CardDAV and Contacts API v3 (including mobile apps, scripts, and Marketplace apps), and manage the setting under Apps > Google Apps > Settings for Contacts > Advanced Settings.

## Evidence and limitations

A 2016 official Google Apps update announcement describing the setting's behavior and scope at that time; it does not reflect the current product state.

[Source](https://workspaceupdates.googleblog.com/2016/08/external-directory-sharing-controls-will-now-include-carddav-and-contacts-apis.html)
