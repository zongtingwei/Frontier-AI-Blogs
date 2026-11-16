---
article_id: a1ccfc5d54385dea5b81
source_content_hash: 9986de1d2583706035daf36c7297513fb450bdd5ee46261c5611df992058f4a2
source_summary_hash: 16828817d0788475becfc588e79f50114de27d73b50869e9ee5e03fb9f3f3848
generated_at: '2026-11-16T11:38:23+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Previously, configuration data was static, but this update gives admins
  the flexibility to configure devices dynamically
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:23+00:00'
  input_hash: a42d29e5c01cab71ab18ed4666d7e74e6dfb9f2f6420db8f7d575c8cd2d1c5f8
---

# Managed iOS app configurations gain token placeholders for user and device information

The blog introduced an extension to managed iOS app configuration in Google Mobile Device Management: administrators could use tokens to represent user- or device-specific information, such as email addresses and device serial numbers, allowing previously static configurations to adapt dynamically to different users and devices. The feature built on remote app configuration introduced in May 2024 and included an example of tokens in XML configuration; gradual rollout to Rapid and Scheduled Release domains was scheduled to start on January 16, 2025, with up to 15 days for visibility.

## Practical use

Administrators could build reusable managed-app configurations with placeholders in fields requiring user email addresses or device identifiers, supporting configuration differences across users and devices.

## Evidence and limitations

At the time, availability covered Business Plus, Enterprise Standard and Plus, Enterprise Essentials and Essentials Plus, Education Standard and Plus, Nonprofits, Frontline Starter and Standard, and Cloud Identity Premium. The source does not list all supported tokens or app compatibility requirements.

[Source](https://workspaceupdates.googleblog.com/2025/01/token-placeholders-managed-ios-applications-mobile-device-management.html)
