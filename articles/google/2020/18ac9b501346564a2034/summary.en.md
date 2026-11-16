---
article_id: 18ac9b501346564a2034
source_content_hash: c90e5481d9a621cb216b14cdc1dc4098251917897cbd9c01674632d11395edea
source_summary_hash: 62ec068fed21bb0738d7fc21fdf580d009f51c7a4e17b7ad8e60700ab4dc6ff4
generated_at: '2026-11-16T12:47:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re now discontinuing the legacy client. To ensure that devices enrolled
  by users with advanced management
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:47:14+00:00'
  input_hash: 1d060c1676186d09bab7caed482054d9fd250f1b12228ad068b062b2fd949d45
---

# Managed Android Devices Must Upgrade to Android Device Policy

Google planned to discontinue the legacy Google Apps Device Policy and required advanced-management devices to switch to Android Device Policy by March 19, 2022; new enrollments would stop on January 19, 2022. Migration required Android 6.0 or later with work-profile support, while basic-management devices needed an OS upgrade to continue enforcing a screen lock.

## Practical use

Administrators could identify affected devices, schedule client migration, and consider basic mobile device management for devices that did not support work profiles.

## Evidence and limitations

This was a historical migration requirement; a later update said all devices using the old policy would lose access during March 2023. Basic-management devices unable to reach Android 6.0 could continue syncing and accessing data but could not enforce a screen lock.

[Source](https://workspaceupdates.googleblog.com/2020/10/google-apps-device-policy-upgrade-android.html.html)
