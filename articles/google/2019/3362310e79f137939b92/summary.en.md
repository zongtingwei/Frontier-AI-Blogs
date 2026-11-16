---
article_id: 3362310e79f137939b92
source_content_hash: 146a87850ae4b694c9e315811665d5e37ac301c74e7c86b93d60ddb01a30c4dd
source_summary_hash: 496a646d54ceb02212d613dfd8f316bff96a4be4c5101efc13f5c377a2696940
generated_at: '2026-11-16T12:49:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: admins will now be able to see the encryption state and the security
  patch level for Android devices
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:39+00:00'
  input_hash: 840cf3d5cb6e104f040e040ac605c91f8e10a8ac37620a1c2bb7acf976b08f89
---

# Encryption Status and Security Patch Information for Basic Mobile Management Devices

The blog introduces encryption status and security patch level visibility for supported Android devices in the G Suite Admin console under basic mobile management; previously, this information was available only for advanced mobile management devices. Admins can view the information on device detail pages and, where supported, use device audit logs and rules to automate mobile management tasks.

## Practical use

It helps administrators assess device security risks, track security improvement efforts, and create access and mobile management rules based on the reported information.

## Evidence and limitations

Support depends on eligible device models and manufacturers. Encryption status requires Android API level 11 or later, while security patch level requires API level 23 or later. Device audit logs are limited to G Suite Business, Enterprise, and Enterprise for Education domains.

[Source](https://workspaceupdates.googleblog.com/2019/09/encryption-status-security-patch-basic-mobile-management.html)
