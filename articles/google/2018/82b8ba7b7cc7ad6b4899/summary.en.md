---
article_id: 82b8ba7b7cc7ad6b4899
source_content_hash: 0f7ff10d8454452ab0e703fa883bd7ce8c42faf92eb070de3ad1827c5ccd1e59
source_summary_hash: b60013079e425c88e63e2158d41af83699a6a6c1bc273629d01c4059456b50fa
generated_at: '2026-11-16T12:43:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: set up managed configurations for Android apps using advanced mobile
  device management
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:05+00:00'
  input_hash: b3b8a08687c316e9df1eecc53f99ae8d441f58efcfbeab353abafc952754cb2f
---

# Google Mobile Management adds support for managed configurations for Android apps

The blog announced that G Suite admins can remotely set up "managed configurations" for Android apps via advanced mobile device management in Google Mobile Management, for example automatic setup for VPN apps. Admins can configure whitelisted Android apps by organizational unit or group in the Admin console, and check whether an app supports managed configurations in the managed Google Play store.

## Practical use

Admins can learn the console path for deploying Android app configurations by OU or group, and how to check whether an app supports managed configurations, useful for deploying enterprise apps like VPNs that require preset settings.

## Evidence and limitations

At the time the feature was limited to G Suite Business, Enterprise, Enterprise for Education, and Cloud Identity Premium editions and impacted admins only; it was rolled back due to technical issues and resumed on June 4, 2018, with gradual rollout up to 15 days.

[Source](https://workspaceupdates.googleblog.com/2018/05/google-mobile-management-managed-configurations.html)
