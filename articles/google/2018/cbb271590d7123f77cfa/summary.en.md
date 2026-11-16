---
article_id: cbb271590d7123f77cfa
source_content_hash: c528f7abe38d9081b4b29e9ea0c358cf4786a891e44ca33bea72f0703f56f6db
source_summary_hash: 380b36dc99563ca9abfb791001513a586d1ebed1d29ace375ebf3a5a23ce08d1
generated_at: '2026-11-16T12:51:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: admins will be able to mandate a password policy on just the apps within
  these work profiles
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:51:52+00:00'
  input_hash: 11f9f609676421643bcc79b235be814aa3a34aac00216e9442ba0f0503ac9739
---

# Enforce a Password Policy on Android Work Profiles

The blog introduces a Google Mobile Management option to apply password requirements only to apps inside Android work profiles, protecting corporate apps and data while leaving personal apps under the user’s control. Administrators enable it in the Admin console under Device management > Android Settings > Work Profile. The option applies only to devices running Android 7.0 or higher; other managed devices in the domain receive the policy across the entire device.

## Practical use

It suits BYOD environments by limiting corporate password strength and length requirements to the work profile and reducing interference with personal use.

## Evidence and limitations

The work-profile-only policy requires Android 7.0 or later; other managed devices receive a device-wide policy. The source does not specify password-rule limits or current product support.

[Source](https://workspaceupdates.googleblog.com/2018/05/enforce-password-policy-on-android-work-profiles.html)
