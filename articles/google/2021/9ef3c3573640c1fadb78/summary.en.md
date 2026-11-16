---
article_id: 9ef3c3573640c1fadb78
source_content_hash: 8f43ce12837bf645d6c8dda707c316571d90a5344f01be93c2f0a661123b24be
source_summary_hash: a7e5f0782afda9cecceb153d6a6b02e883382241e799128e001667f1343c0ef2
generated_at: '2026-11-16T12:46:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Now, there's a separate "Settings" checkbox which allows you to assign
  privileges related to calendar settings separately from resource management.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:46:16+00:00'
  input_hash: 2eeb555a92ddfec261ff2f5da03dfb23a32946f6eedfb1fc9fc44bb7fdb1ef21
---

# New Calendar Admin Privilege Hierarchy in the Admin Console

The blog describes a change to Calendar privileges in the Admin console. The former “All Settings” control covered both calendar settings and resource management; a separate “Settings” checkbox now allows calendar-setting privileges to be assigned independently, enabling more specific administrative roles.

## Practical use

Useful for creating fine-grained custom roles for building and resource management, room-insight viewing, or calendar-setting changes.

## Evidence and limitations

Existing pre-built and custom roles are not affected by the hierarchy change. Administrators must configure privileges under Account > Admin roles > Calendar, and the feature applies to administrators.

[Source](https://workspaceupdates.googleblog.com/2021/02/new-calendar-admin-privilege-hierarchy.html)
