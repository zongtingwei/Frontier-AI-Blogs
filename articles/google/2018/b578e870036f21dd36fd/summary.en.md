---
article_id: b578e870036f21dd36fd
source_content_hash: 0f8c4abe0cfdc0088629cd503e5221220fdeda7418ad069ddf7babaf179c9610
source_summary_hash: 0102e3f51f6c2916216f56ebb32b98912199c21c2b46e8b2cb834472c58a3c36
generated_at: '2026-11-16T12:43:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we’re introducing three new Gmail privileges that G Suite super admins
  can grant to other users
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:18+00:00'
  input_hash: 3ca1bb657863719efbf60d6965558e7976b8f038dc175cbacc6d8c9d6b71391e
---

# G Suite Adds Three New Delegated Gmail Admin Privileges

The blog announced that G Suite super admins could delegate three new Gmail privileges to other users without granting super admin status: (1) Email Log Search, for tracking message delivery, viewing policy impact on email flow, and identifying connecting server IP addresses; (2) Access Admin Quarantine, letting users allow or prohibit quarantined messages without viewing or changing quarantine settings; (3) Access Restricted Quarantines, limited to quarantines where the user is in the reviewers group. Delegation was done via CREATE A NEW ROLE in the Admin console under Services > Gmail.

## Practical use

Helps G Suite admins distribute email security operations (log search, quarantine review) to non-super admins, reducing over-granted privileges.

## Evidence and limitations

Published January 2018 for both Rapid and Scheduled Release tracks and all G Suite editions, with full rollout in 1–3 days and admin-only impact; a historical report, current behavior should be checked against current documentation.

[Source](https://workspaceupdates.googleblog.com/2018/01/gmail-delegated-admin.html)
