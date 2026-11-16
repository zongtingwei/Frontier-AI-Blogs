---
article_id: 1de96cdab939760e544a
source_content_hash: 94be242ceaeb7ef9463a34a29e2c194daab4d5effe8ccf6b9f353874676d4e87
source_summary_hash: e951ffc3c8c176bd69490491708bc67bb5ebad3722b3dec1dda86e5c5b695f16
generated_at: '2026-11-16T13:13:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Once the specified time has passed, users will be removed from the
  group automatically
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:35+00:00'
  input_hash: a3c685d64dabbeb6a0ca21761dc2e10b7f2b01cea83489d16a3df16733ab767f
---

# Automatic Group Membership Expiration Generally Available

The Cloud Identity Groups API feature for expiring group memberships is generally available. Administrators can set how long users and service accounts remain members of a group, after which they are removed automatically. The feature is available for new and existing groups and can reduce group-management work while limiting access to members who still need it.

## Practical use

Administrators and developers can use the API to set expiration for temporary project members, external collaborators, or service accounts and reduce lingering permissions.

## Evidence and limitations

The blog listed support for Google Workspace Enterprise Standard and Enterprise Plus, G Suite Enterprise for Education, and Cloud Identity Premium. It explicitly listed Workspace Essentials, all listed Business editions, Enterprise Essentials, and G Suite Basic, Business, Education, and Nonprofits as unsupported at that time.

[Source](https://workspaceupdates.googleblog.com/2021/02/automatic-membership-expiration-google-groups-generally-available.html)
