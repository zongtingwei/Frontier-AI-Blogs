---
article_id: 334793f1f9527f0df1d0
source_content_hash: 59db658b0551a2d5e4de0de9185fb01966c26ee723fa465eba12f14f6040db84
source_summary_hash: 874a42bc42cd84d8d02835a4889b4adfacd0a764581a68908b8ba8c3fbc15f52
generated_at: '2026-11-16T12:45:44+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: You can now bind multiple Android enterprise mobility management providers
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:44+00:00'
  input_hash: 5e626743130c0a2e8efebddb7f18d3adb194216cb22ad9f7212ee487592d6db4
---

# Support for Binding Multiple Android Enterprise EMM Providers

The blog announces that Google Workspace can now bind multiple Android Enterprise Mobility Management (EMM) providers, whereas an organization previously could bind only one. Administrators can assign different EMMs to user groups, use multiple instances of the same provider, and run EMMs in parallel for phased migration; private-app availability and the access method for Managed Google Play require special attention when multiple EMMs are used.

## Practical use

This is useful for organizations with different device-management scenarios, cloud and on-premises instances, or a migration from an old EMM to a new one that needs to proceed in stages.

## Evidence and limitations

The blog recommends reviewing the effect of multiple EMM bindings on private-app availability and requires the EMM iframe to access Managed Google Play. It provides no migration-risk, capacity, or performance data.

[Source](https://workspaceupdates.googleblog.com/2023/10/bind-multiple-android-enterprise-mobility-management-providers.html)
