---
article_id: 0ee73f5329bf46fd9dcf
source_content_hash: d8f9bc7f2bd08a9b977f50780aeb1855f1000e015dca2ae9e21a761c6194e8cd
source_summary_hash: 93ede2fd997bb2a28ee55882e549f076f43ec8f35b1206bc2f7c2f5fdbbf5b8b
generated_at: '2026-11-16T12:42:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Admins can now label a [Google Group](https://support.google.com/a/answer/33329?hl=en)
  as “Locked,”
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:09+00:00'
  input_hash: afc8a6ce8c1506c0281d86dc54a27d2098bfcc159156257350d96bc5c6fc6b9c
---

# Available in Open Beta: Prevent Sensitive Changes by Locking Groups

The blog announces that admins can label a Google Group as "Locked," heavily restricting changes to group attributes (such as name and email address) and memberships. This helps admins who sync groups from external sources, such as Entra ID, and want to prevent desynchronization or restrict changes to sensitive groups. Once locked, only Super Admins, Group Admins, and Group Editors with a "Locked Groups" condition can modify the name, description, email, aliases, labels, memberships, roles, delete the group, or set membership expiry; posting, member visibility, and moderation settings are unaffected. The feature began a gradual rollout on December 10, 2024 and, as open beta, requires no additional sign-up.

## Practical use

Admins can lock groups synced with external identity systems or sensitive groups to prevent manual changes from breaking synchronization, and can manage locked groups through the Cloud Identity Groups API (beta).

## Evidence and limitations

The feature is limited to Enterprise Standard and Plus, Enterprise Essentials Plus, Education Standard and Plus, and Cloud Identity Premium customers; locking does not affect access and content moderation settings or member removals due to existing expiry.

[Source](https://workspaceupdates.googleblog.com/2024/12/locked-groups-open-beta.html)
