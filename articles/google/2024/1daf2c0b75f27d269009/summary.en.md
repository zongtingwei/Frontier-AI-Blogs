---
article_id: 1daf2c0b75f27d269009
source_content_hash: d1c028a9257646f36585037067b6dc17ee378063dae9c376afa6eb583bc770e0
source_summary_hash: 7ef6efc223d12d1792a00f21215817df3cd910ab75884199b8ac9e6a46d62319
generated_at: '2026-11-16T11:39:11+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The new roles of Groups Editor and Groups Reader offer delegated admin
  permissions for groups
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:11+00:00'
  input_hash: 8377ab80f9760133c02a74a0f4e393f8ccdb93ac10f07804d74e0377e44a3f6c
---

# Groups Editor and Groups Reader roles become generally available by group type

The blog announces general availability of the Groups Editor and Groups Reader roles for security and non-security groups. Unlike the Groups Admin role, which has access to all groups, these delegated roles can use conditions to limit access to sensitive groups.

## Practical use

This is useful for separating group-management responsibilities and reducing the scope of administrator access to all or sensitive groups.

## Evidence and limitations

The feature is available for eligible Google Workspace Enterprise and Education editions. Administrators must configure groups and roles through the Cloud Identity Groups API, Admin console, or Admin SDK Groups API. End users have no required action.

[Source](https://workspaceupdates.googleblog.com/2024/12/provision-groups-admin-role-for-specific-group-types-general-availability.html)
