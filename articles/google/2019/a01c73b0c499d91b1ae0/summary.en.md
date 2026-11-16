---
article_id: a01c73b0c499d91b1ae0
source_content_hash: b9674ffc110c447ba0ca6a791608d6edaa86c342d0127fd41c90e0131689692a
source_summary_hash: d9fe88e468c5bde4b86b252a738233a3f39ec2250021e209443b5b68e2517352
generated_at: '2026-11-16T12:49:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: On September 16, 2019, we’ll begin gradually rolling out a new Android
  management system called “Android Management API.”
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:37+00:00'
  input_hash: 1a7de4263a6559460644753863abc9e5c46275eeef8729e15d76555c67d4dc71
---

# New Android Management Client for Devices Registered After September 16, 2019

Google began a staged rollout of Android Management API, with newly registered eligible devices using Android Device Policy instead of Google Apps Device Policy. Eligibility includes Android M or later, support for work profiles and company-owned fully managed mode, and advanced mobile device management on the user account; previously enrolled devices were unaffected. New capabilities include zero-touch enrollment, always-on VPN, lock-screen controls, and blocking CTS-incompliant devices, while device-admin mode, some Work Profile setup options, and account wipe for company-owned fully managed devices were removed; wipe behavior for fully managed devices also changed.

## Practical use

Administrators can prepare new-device enrollment, user communications, and legacy-system migration while checking which management client controls each device.

## Evidence and limitations

The rollout could take several months, with primary administrators notified about three weeks before domain impact. Some migration paths require a factory reset and re-registration, and the post does not specify an automatic migration date for existing devices.

[Source](https://workspaceupdates.googleblog.com/2019/09/new-android-device-management-client-policy-API.html)
