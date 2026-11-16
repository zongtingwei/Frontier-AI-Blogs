---
article_id: 9dfe7c814e8d45bae600
source_content_hash: f1c2bae12c0de6e2b25f1410669dda57e39b034661389a05373f21e131ade98e
source_summary_hash: d74839d96c51e2430d7be22f9438ea6ffe9e941e420c53b0cfa940fd430e3f18
generated_at: '2026-11-16T12:52:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: preventing their users from syncing corporate data on jailbroken iOS
  devices
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:52:33+00:00'
  input_hash: bad7fedf73c91d848de647c382cb281dd48387ad190438ff4b6e6b9cf3451f11
---

# Protect Corporate Data on Compromised iOS Devices

Google Mobile Management added a setting to detect jailbroken iOS devices and prevent them from syncing corporate data. Administrators must enable it under Device Management > Advanced Settings > Security, and iOS Advanced Mobile Management must already be enabled; the setting is off by default. Devices also need the Google Device Policy app, which regularly checks jailbreak status and notifies users of the result.

## Practical use

This provides a mobile-device-management control to restrict access from jailbroken devices and reduce the risk of corporate-data synchronization.

## Evidence and limitations

It requires advanced iOS management and the Device Policy app; the blog describes the access-control capability but provides no measured security effect or false-positive data.

[Source](https://workspaceupdates.googleblog.com/2017/12/protect-corporate-data-on-compromised-ios-device.html)
