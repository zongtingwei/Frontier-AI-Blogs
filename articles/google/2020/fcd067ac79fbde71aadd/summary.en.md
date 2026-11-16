---
article_id: fcd067ac79fbde71aadd
source_content_hash: c104fcf844d2be9ba6fc238114afc77e18cd9a73de3787deb017c650359543eb
source_summary_hash: 884e2ed7385a71d2e67186c811a8c3e9c9defa6c1d0dfb756aff1223d6a598df
generated_at: '2026-11-16T12:41:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: users who still have two different profile photos will be migrated
  to a single profile photo
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:18+00:00'
  input_hash: 084c22aac4ac449e5ee970150fe96cc0bb37fe5f5d8b40b12a33c00bb6bbdc82
---

# Profile Photo Updates: Unified User Photos and New Admin Controls

The blog described how Google unified user profile photo display: starting August 25, 2020, users who still had two different photos (a Gmail photo and a Google Account photo) would be migrated to a single photo (their current Google Account photo) with no user action required. Admins can add, replace, or delete user profile photos via the Admin console or the Admin SDK Directory API; previously set photos are kept in the user's Album Archive at get.google.com/albumarchive. User-updated photos are visible to everyone across Google products, while admin-set photos are visible only within the organization and to external users the user interacts with.

## Practical use

Admins can confirm the migration requires no user action, learn how to manage photos via console or API, and understand visibility differences between user-set and admin-set photos when planning photo policies.

## Evidence and limitations

Migration is an extended rollout that may take longer than 15 days; visibility differs between user-updated and admin-added photos, and admins can separately control whether users may change their own photos.

[Source](https://workspaceupdates.googleblog.com/2020/08/profile-photo-update-admin-controls.html)
