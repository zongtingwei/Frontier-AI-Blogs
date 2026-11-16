---
article_id: 1b76d87a9ad287b48205
source_content_hash: c32d82e018f1b4bb6c1d16a417c2a29d36ef2a5021373bd00ea551a9b796ec75
source_summary_hash: f012e759ab8e84c72e968bdbd3d34ec54746f30f60a9093ab84e83c45c075fc9
generated_at: '2026-11-16T12:43:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: If a user doesn’t take action within 24 hours of receiving the notification
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:07+00:00'
  input_hash: e33303ef3d6873e281a09c7834a5ebaad8ecb732237dfee677730119d22a6326
---

# Securing corporate data on employee iOS devices with managed apps

The blog announced that domains with advanced mobile device management enabled could designate iOS apps as “managed”: preventing data backup to iCloud, blocking unmanaged apps from opening managed app files, and optionally auto-removing the app when the MDM profile is removed. Users confirm via the Google Device Policy app; after 12 hours without action they get another notification, and after 24 hours they lose access to corporate data anywhere on the device. Managed status affects both personal and corporate data in the app.

## Practical use

Lets admins configure the managed option when whitelisting iOS apps and understand the notification timeline (12/24 hours) and access consequences.

## Evidence and limitations

A 2018 announcement for domains with advanced MDM, with extended rollout (potentially over 15 days); making a managed app unmanaged requires users to first remove the Device Policy Payload Profile.

[Source](https://workspaceupdates.googleblog.com/2018/08/secure-corporate-data-on-employee-ios-devices-with-google.html)
