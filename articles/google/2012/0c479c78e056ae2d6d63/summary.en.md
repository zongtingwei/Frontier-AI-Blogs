---
article_id: 0c479c78e056ae2d6d63
source_content_hash: 8736022a924c16b456560b82c295b0d0849363f1d451b3460a219e1db1e9de4d
source_summary_hash: e764ba1f0830a1519ef7639623137caf86ce61527ab3af2d029378066272d569
generated_at: '2026-11-16T12:45:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: You can only restore users that have been deleted in the past five
  days.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:23+00:00'
  input_hash: 587d04cf7e8b9407871a7d896b222d44b2094398291acbb81919ad1ef3566fb3
---

# Google Apps Admin Console Adds Undelete User Feature

The blog announced that, in response to frequent customer requests, admins can now restore recently deleted users in the Google Apps control panel, recovering most if not all data. Conditions apply: super administrator privileges are required, only users deleted within the past five days can be restored, and the deleted username must not conflict with an existing group name or another active user's email address or alias. An available user license is also required, and the undelete option is only visible in the top-level organization.

## Practical use

Helps admins understand the eligibility conditions and common error messages for this restore feature, avoiding failed recoveries due to license limits or username conflicts when handling accidental deletions.

## Evidence and limitations

Applies to Google Apps editions as described at the time; the restore window is five days, after which this feature cannot be used.

[Source](https://workspaceupdates.googleblog.com/2012/06/accidentally-deleted-user-undelete-user.html)
