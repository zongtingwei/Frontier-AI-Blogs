---
article_id: 93eccf6812e5e1e51103
source_content_hash: 8bf9440f60de22bd7a447d8ebb7ecf40773b4718e869007b361d313bc26b8ef1
source_summary_hash: 5ff9bc5444ff836dceed9f96f728f426d9d3c14eb15c3784f663677d1fb88762
generated_at: '2026-11-16T12:53:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: enables developers to build admin tools that can perform role management
  programmatically
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:36+00:00'
  input_hash: 03b5fe3aaa2dae1db25afda4da09b299dea04be1b9e7a441f28a03c231b860c0
---

# Google Apps Admin SDK: Introducing the Roles API

The blog announced the Roles API (part of the Admin SDK Directory APIs). Admin role management had previously been available only via the Admin console UI; developers can now programmatically create, assign, and update admin roles. Examples given: a third-party user management app can selectively expose DA capabilities like creating/deleting users and resetting passwords, an MDM developer can display functionality based on the logged-in DA's privileges, and admins can programmatically create reports on role assignments.

## Practical use

Useful for admins building internal tools on the Admin SDK and third-party tool developers who need to control delegated admins' capabilities within their applications programmatically.

## Evidence and limitations

A launch announcement from its time; API capabilities should be checked against the documentation of that era, and no interface details or code samples are provided.

[Source](https://workspaceupdates.googleblog.com/2015/10/google-apps-admin-sdk-introducing-roles.html)
