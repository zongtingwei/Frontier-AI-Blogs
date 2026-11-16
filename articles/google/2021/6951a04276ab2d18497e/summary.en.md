---
article_id: 6951a04276ab2d18497e
source_content_hash: 4448cae4f942ef3628cd78a7b6af09717fc8227edc2d07475dbbd4008082e367
source_summary_hash: 6185a8e9ef9d332c07a8c80440ae7bb9a5897949b8e9b5ec8d98cb25881cc900
generated_at: '2026-11-16T13:13:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins can now specify which attributes they’d like to make available
  for the LDAP Client
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:05+00:00'
  input_hash: c4e2f1ef0d57b15b3cfab3019f9722dd1b09045ec990cf3708dc5aa895811277
---

# Specify Which Attributes Are Available for the Secure LDAP Client

Secure LDAP added attribute selection so administrators can choose system attributes, organization-visible public custom attributes, and private custom attributes visible only to users and administrators. System attributes cannot be disabled; private attributes may expose personal information, and attribute names must follow character and uniqueness rules. If a custom name matches an existing system attribute, the LDAP response returns the system attribute value.

## Practical use

Administrators can limit LDAP responses to the attributes needed by traditional LDAP applications connecting to Google Workspace or Cloud Identity.

## Evidence and limitations

Private custom attributes should be configured cautiously because they are exposed to the LDAP client; values for attributes whose names violate the stated rules are excluded from LDAP responses. Availability was limited to the customer editions listed in the original blog.

[Source](https://workspaceupdates.googleblog.com/2021/05/specify-available-attributes-for-secure-ldap-client.html)
