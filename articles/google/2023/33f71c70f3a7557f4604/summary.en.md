---
article_id: 33f71c70f3a7557f4604
source_content_hash: e4c573a00778682541c2d17bfd4e659c0cd21b714818be88d8a064b22cd1673f
source_summary_hash: 097df013840ee192f6f1e74a6f196e4163e115ceb1bd9367d2c3474d7233290d
generated_at: '2026-11-16T12:44:50+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Currently, when admins make a policy change that results in an app
  going from unmanaged to managed
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:50+00:00'
  input_hash: 3e2ca61ec38f1f8760a723fd3bd6198d6795811bc6d871b559b93de0639eb295
---

# Updated Grace Periods for Resolving Policy Violations in Managed iOS Devices

The official report explains that when an administrator changes an app from unmanaged to managed and a policy violation is detected, users currently receive a 24-hour grace period to comply. The operation of this grace period is being adjusted to improve compliance and reduce inadvertent circumvention. If managed applications do not meet the administrator’s access policies, access to Google Workspace data is deactivated until users complete the required steps.

## Practical use

Administrators can use this guidance when planning managed-app changes on iOS, notifying users, and protecting access to sensitive Workspace data. End users can use it to understand that corrective compliance steps are required after a violation.

## Evidence and limitations

The post does not specify the revised grace-period duration or the complete new rules; it only says that several operating components will change. Availability is limited to the listed Google Workspace and Cloud Identity Premium customers, and actual access still depends on administrator configuration.

[Source](https://workspaceupdates.googleblog.com/2023/12/updated-grace-period-for-managed-ios-device-policy-violations.html)
