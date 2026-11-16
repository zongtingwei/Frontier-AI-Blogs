---
article_id: f60ea4a98a3a44a3ea4d
source_content_hash: 15fa73fa614d75611a06c3ee159a4ca1b7298dc2752c500395281c717c1dbc73
source_summary_hash: 507b31df87215e37d9579aaa61075d0179c8d50c012141893ece5841bee77f3f
generated_at: '2026-11-16T11:51:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: With this update, Admins can now set specific criteria for when Managed
  Play apps update
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:37+00:00'
  input_hash: 5bc4e88f63ce99ded6e89d98126426876572dee603bff9df045da9f1bc3bb890
---

# Admins Can Specify Update Policies for Individual Android Apps

Administrators can choose immediate or postponed updates for managed Android apps and configure the policies by organizational unit or group. High-priority mode updates an app immediately after a developer publishes a version; postponed mode prevents automatic updates for 90 days, then installs the version when the device is on Wi-Fi, charging, and the app is not in use. Users can still update manually, and the feature is off by default and limited to specified Workspace and Cloud Identity editions.

## Practical use

The policies allow organizations to balance prompt fixes with controlled rollout timing and apply different rules to groups.

## Evidence and limitations

Users can still update apps manually in postponed mode. Support is edition-dependent; several Business, Nonprofits, and Cloud Identity Free editions are excluded.

[Source](https://workspaceupdates.googleblog.com/2022/04/specify-how-individual-android-apps-update-admin-console.html)
