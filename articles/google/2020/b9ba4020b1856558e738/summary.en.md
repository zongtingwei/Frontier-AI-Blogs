---
article_id: b9ba4020b1856558e738
source_content_hash: 874deb6e7b19adaec2f7d9e82d1561d1c039d5fb658e8d65c384300cbdec0146
source_summary_hash: 24c8732aeace138da199f86168c4e88bfc6915afe81e86df46e2c41d421bf6d5
generated_at: '2026-11-16T12:48:03+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This will enable you to create and manage Google Groups and their memberships
  for your domain via API
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:03+00:00'
  input_hash: 0220b585664fe8106383ef073d0d7bb52f86521f04687b7d97f9fbd89b68ebe4
---

# Cloud Identity Groups API beta enables programmatic group management

The blog introduces the Cloud Identity Groups API beta for creating and deleting Google Groups, reading and updating group metadata, adding or removing members, and changing member roles. Unlike the earlier Admin SDK approach, which was limited to domain administrators, the new API also lets non-admins manage groups within their permitted scope, while groups remain manageable through the web UI, Admin console, or API.

## Practical use

Useful for integrating group creation, membership synchronization, and role changes into business systems without granting full administrator permissions for a narrowly defined task.

## Evidence and limitations

The feature was in beta, and operations remained limited by the caller’s permissions and group scope. The blog provides no performance, quota, or migration-compatibility data.

[Source](https://workspaceupdates.googleblog.com/2020/08/new-api-cloud-identity-groups-google.html)
