---
article_id: baf5470567c0c204bced
source_content_hash: 44da7c839c41f27d78127aeefdc656f9ccf20178da7bcff2b74a2f4bd35cfe94
source_summary_hash: 8d1b18c2331b59724813e9b37797eeeba140164cd77cba98d9b738bb01035053
generated_at: '2026-11-16T12:53:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: add custom attributes for your users
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:23+00:00'
  input_hash: dd7bef3ca311df040b0c3f80a6c0a3e0a4bc22a22a86f221280d7ad2b4e41b64
---

# New features in Admin SDK: Custom user attributes, and opening up access to all domain users

The blog introduces two Directory API updates: custom user attributes (e.g. projects, desk number, job level, hiring date) that support various data types and single or multi values, can be configured as public to the domain or private to admins and the user, and once defined behave like regular profile fields for get, set, and search; and opening read access to the Directory API so any domain user (not just admins) can read any user's profile, while respecting ACL and profile sharing settings.

## Practical use

Helps developers build business applications such as corporate yellow pages, expense approval, or vacation management using custom attributes and domain-wide profile reads.

## Evidence and limitations

Describes Admin SDK features as of 2014; custom attributes require schema definition first, and the open read access remains constrained by ACL and profile sharing settings.

[Source](https://workspaceupdates.googleblog.com/2014/09/new-features-in-admin-sdk-custom-user.html)
