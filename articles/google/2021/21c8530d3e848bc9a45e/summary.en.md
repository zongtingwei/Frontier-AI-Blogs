---
article_id: 21c8530d3e848bc9a45e
source_content_hash: a09c890fafb227be17562867a5e1d12c9fcfac7ebf21f69f2c5b6e28b3c40db8
source_summary_hash: 6605dde28412486d0511955e0f856140187d35c214096507a7e904d63d067638
generated_at: '2026-11-16T12:46:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: You can now deploy and manage Google Credential Provider for Windows
  (GCPW) in the Admin console.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:46:02+00:00'
  input_hash: 95cad19f7e5e1a3732b1d810aede16e178e29f3453f93d093c7c01788d2c1070
---

# Deploy and Manage Google Credential Provider for Windows Through the Admin Console

Google Credential Provider for Windows (GCPW) can now be deployed and managed through the Admin console instead of by editing registry entries on each device. Administrators can download an organization-specific installer and centrally configure settings such as offline access and multiple-account management; GCPW retrieves and applies the settings when a user signs in, and console settings may take up to one hour to take effect on a device.

## Practical use

This is useful for organizations without standard software-deployment tools that need centralized Windows 10 sign-in, 2-step verification, and single sign-on configuration with less per-device maintenance.

## Evidence and limitations

The feature is administrator-focused, with no end-user impact before configuration. Admin console settings supersede registry settings, and existing installations require a token to be managed from the console. The post describes the GCPW and Windows 10 scope at that time and does not establish current product status.

[Source](https://workspaceupdates.googleblog.com/2021/01/google-credential-provider-windows-admin-console.html)
