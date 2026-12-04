---
article_id: 1e5ea2aa416f78d6e302
source_content_hash: 370527b4f7b356f91255b33afb34646e294e7e68daee692cee9ee6312111893d
source_summary_hash: c27a36bce431f320201a63b262df0454356aab3777a6b37485f93d23ceaa5983
generated_at: '2026-12-04T12:16:31+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Owners skip custom roles, so until now it was one or the other.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:31+00:00'
  input_hash: 8cec209051f9d6845c051f3633b96c4f361a8191e3a6aea35270b3145856af25
---

# Custom roles can receive Owner admin permissions

The blog explains that Owner access could then be enabled on a role's Permissions tab in Organization settings. Members of groups assigned to the Custom role receive full admin access while remaining subject to that role's limits on models, connectors, and features. The feature was in beta on Claude Enterprise and excluded actions reserved for the Primary Owner; an Owner should be added to the group before their role is changed.

## Practical use

This lets enterprises grant full admin permissions to designated people while retaining governance boundaries for models, connectors, and features.

## Evidence and limitations

It was limited to the Enterprise beta at the time and did not cover Primary Owner-only actions. Anyone managing Identity & Access can also enable it for their own role, so that permission should be restricted to trusted people.

[Source](https://claude.com/changelog/custom-roles-owner-access)
