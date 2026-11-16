---
article_id: 871f074383a7b0be97c3
source_content_hash: 9fafb54c4de1c7b0c3413dd2cce213deb72169bebc4c0b3a2cdfdd84a54bd587
source_summary_hash: 7e5728ec1474d7bedd7cc68de0434a8599543fa0176ccbba231ea3647548cb27
generated_at: '2026-11-16T12:45:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Added the ability to synchronize only passwords that have changed since
  the previous sync
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:57+00:00'
  input_hash: 303f065fd75d2beb34243b5e098c7781d342f4c3fb65c36d04275fe82cd65a01
---

# New version of Google Apps Directory Sync tool available

The blog announced a new version of the Google Apps Directory Sync tool with improvements including: synchronizing only passwords changed since the previous sync, an option to prevent a sync from suspending/deleting admin accounts not found in the LDAP server, improved sync simulation UI performance, support for Base64-encoded passwords, logs encoded in UTF-8 by default for non-ISO characters, a logging level menu ordered by decreasing verbosity, and logging for suspended accounts not deleted due to the current configuration.

## Practical use

Administrators configuring LDAP sync can use the incremental password sync, admin account protection, and logging improvements to reduce accidental account deletion and improve sync efficiency.

## Evidence and limitations

Information is from a 2011 tool version announcement; feature state should be checked against the release notes of that time. Covers Google Apps, Business, Government and Education editions.

[Source](https://workspaceupdates.googleblog.com/2011/11/new-version-of-google-apps-directory.html)
