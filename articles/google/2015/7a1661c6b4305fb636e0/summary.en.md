---
article_id: 7a1661c6b4305fb636e0
source_content_hash: 17723c24be40514b793870ef858b4141885a415e6ba2e89bef6377ac0a788f71
source_summary_hash: 5eae1d5f3c2172e2c3a69e29f354be65788573d9d726cbbb0b3185e3500475c9
generated_at: '2026-11-16T12:54:46+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The release fixed an issue where, after failing to retrieve the email
  address attribute for an account from Active Directory
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:46+00:00'
  input_hash: 80ef9e00bca636653c29d74d0395610e88664044438fc03e3ece132ff7bd91ee
---

# Google Apps Password Sync 1.4 fixes a crash

The blog announces Google Apps Password Sync 1.4, which fixes a silent crash after GAPS failed to retrieve an account’s email address attribute from Active Directory. The issue had only been observed on Windows Server 2003 at the time, but the official recommendation was to upgrade regardless of the Windows Server version.

## Practical use

Useful for administrators synchronizing accounts between GAPS and Active Directory, reducing silent exits caused by an attribute retrieval failure.

## Evidence and limitations

The blog only says the issue had been observed on Windows Server 2003; it gives no further information about other versions or additional fixes.

[Source](https://workspaceupdates.googleblog.com/2015/06/updated-version-of-google-apps-password.html)
