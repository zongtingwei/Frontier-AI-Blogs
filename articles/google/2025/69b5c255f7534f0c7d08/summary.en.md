---
article_id: 69b5c255f7534f0c7d08
source_content_hash: fd831d83a31c50763f473844228ec48ae94dd664dcdc1c08661682ff55f2ca0d
source_summary_hash: c319862538651d7291afc7e45f764489693f5e60a74441136c10cda699031777
generated_at: '2026-11-16T11:34:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: they will have the option to proceed despite the warning
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:58+00:00'
  input_hash: 9c60fc8b1572e54341f918f185ed17e692513cecf81ed2472884ac941a9e8446
---

# Google Workspace adds Warn mode for Context-Aware Access

The blog introduced a “Warn” action for new or existing Context-Aware Access (CAA) levels, assignable by organizational unit or group. Users who did not meet access conditions would receive a warning with reasons and remediation guidance but could still proceed; persistent device and session noncompliance would trigger a warning once every 48 hours, with sent and viewed events available for auditing. A gradual rollout was scheduled to begin on August 5, 2025, with up to 15 days for visibility.

## Practical use

Administrators could prompt users to take actions such as updating their operating systems before enforcing access blocks, and track notifications through warning sent and viewed records.

## Evidence and limitations

Warn mode itself does not block access, and the source provides no quantitative evidence of security improvements or reduced administrator workload. Availability covered Frontline Standard/Plus, Enterprise Standard/Plus, Education Standard/Plus, Enterprise Essentials Plus, and Cloud Identity Premium; the security investigation tool was available only to select customers.

[Source](https://workspaceupdates.googleblog.com/2025/08/context-aware-access-levels-warn-mode.html)
