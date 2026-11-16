---
article_id: bbcb53e4000bd2311acb
source_content_hash: 31812a166a9faf9b5b1c72df422c93806b634174be207204900b59a8bf3ee54a
source_summary_hash: 735a3f6bb073ddb81e93d90eb863efea9d8cc747ed4e88652b4e90d33bdbe8ef
generated_at: '2026-11-16T12:42:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the “Security Center” privilege was also checked by default
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:37+00:00'
  input_hash: 9212abc8ca97ffd02f4e65bfa5668b9a106a4fdb5a61a6930e12401644ecfb55
---

# Changing Default Scope for Service Settings Delegated Admins

G Suite changed the default scope for delegated admins with the Service Settings privilege: previously, assigning this privilege also checked the Security Center privilege by default; now Security Center must be granted specifically. Some delegated admins may consequently lose security center access, and a Super Admin can re-grant it at Admin console > Admin roles. Full rollout began February 3, 2020, with no impact on end users.

## Practical use

Domain admins can use this to diagnose delegated admins losing security center access and re-grant the Security Center privilege as needed.

## Evidence and limitations

The change affects only delegated admins holding the Service Settings privilege; the post describes the February 2020 change in default behavior.

[Source](https://workspaceupdates.googleblog.com/2020/02/security-center-delegated-admin-service-settings.html)
