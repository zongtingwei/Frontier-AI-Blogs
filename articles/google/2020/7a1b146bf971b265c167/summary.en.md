---
article_id: 7a1b146bf971b265c167
source_content_hash: 6ddab37d06e00bc104ac1b4eb6a9b81dd2f59eb7a8f2f6ebaaace7ffb4774ea6
source_summary_hash: 54d8ca46bca0af787f0b57d3c20bc8dd8f684dee8ed6a2b215d4fc9f28349fe5
generated_at: '2026-11-16T12:41:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Previously, controls were only available at the organizational unit
  (OU) level
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:36+00:00'
  input_hash: 954e78529e398b25c98c063abf1f2333cc5cedec8348e37d75d4b95e7a14b22f
---

# Use Group-Based Controls for LDAP Client Access Permissions

The blog announces that admins can now configure access permissions for an LDAP client by group, whereas controls were previously only available at the organizational unit (OU) level. LDAP clients are part of the secure LDAP service, which lets users access traditional LDAP-based apps and IT infrastructure with their G Suite credentials; the new feature allows or prevents specific groups of users from signing in to an application.

## Practical use

Admins can add group-based controls to existing or newly configured LDAP clients to ensure only appropriate users access specific applications, achieving finer-grained permissions than OU-level control.

## Evidence and limitations

The feature applied only to the premium editions listed at the time (G Suite Enterprise, Education editions, Cloud Identity Premium), not to Basic, Business, Nonprofits, or Cloud Identity Free; rollout began gradually on June 9, 2020.

[Source](https://workspaceupdates.googleblog.com/2020/06/use-group-controls-for-ldap-clients.html)
