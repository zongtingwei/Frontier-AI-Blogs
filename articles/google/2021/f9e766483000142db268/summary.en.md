---
article_id: f9e766483000142db268
source_content_hash: 0da09fc7b54452657636fc2aca2a5383f5f47b46139ad88e3434db297dedd2de
source_summary_hash: 46f1d39759022e5ec8574b117c0d3b36177b4fcfdbfe3885f0c6ea200ea34aa1
generated_at: '2026-11-16T12:42:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: dynamic groups can now be defined by querying custom user attributes
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:42:54+00:00'
  input_hash: 2ea1287166d9124bfd8c631dd3ef652b97ff56639627460ae7ac409db077b0d3
---

# Make Dynamic Groups More Powerful with Custom User Attributes and Organizational Unit Queries

The blog adds two query types for dynamic groups. Groups can be defined by custom user attributes, which is available as an open beta without sign-up, or by users’ Organizational Unit membership, which is generally available. Administrators can use these conditions to automate email lists, access controls, and group policies, such as selecting users by subsidiary location or a job_skill attribute.

## Practical use

This is useful for organizations that maintain custom user fields or Organizational Units and want membership to update automatically with less manual administration.

## Evidence and limitations

The features are available only to Enterprise Standard, Enterprise Plus, and Education Plus customers, and custom-attribute queries remain in open beta. Administrators must define the relevant fields or Organizational Units first; the blog gives no update-latency or large-scale performance data.

[Source](https://workspaceupdates.googleblog.com/2021/12/dynamic-groups-custom-user-attributes-orgunit-.html)
