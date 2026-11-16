---
article_id: 0b0d583234329b504371
source_content_hash: d47280d301683a57ed74efdafa2916126d6a1ec4678caf46b57cd3e2d4f29042
source_summary_hash: 3552d0c37b30f51831db3cc4e6b8ba8f20b41af10d441ce3a81cb03a4c31460f
generated_at: '2026-11-16T11:41:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Using context-aware access, you now have the option to automatically
  block access to Google Workspace data
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:41:29+00:00'
  input_hash: 67b59bcb2e6c1ac9ada9d4cdf0251b088f371e0a3a9f8217f94cd74a0bf5a0ac
---

# Block Compromised Mobile Devices with Context-Aware Access

Google Workspace Context-Aware Access added an option to automatically block Android and iOS devices from accessing Workspace data when compromised-device signals are detected. Examples include jailbreaking, bypassing security controls, and modifying restricted settings; administrators can create rules and review compromised-device event reports in the Security Center.

## Practical use

Organizations can include device security status in access control, automatically blocking Workspace data access for detected compromised mobile devices and providing an administrative review location.

## Evidence and limitations

The blog gave examples of compromise signals and configurable rules but no accuracy, false-positive, or security-effect measurements. The capability was limited to the listed Enterprise, Education, Frontline, Enterprise Essentials Plus, and Cloud Identity Premium editions.

[Source](https://workspaceupdates.googleblog.com/2024/05/block-compromised-mobile-devices-using-context-aware--access.html)
