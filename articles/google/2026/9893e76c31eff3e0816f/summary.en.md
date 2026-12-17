---
article_id: 9893e76c31eff3e0816f
source_content_hash: c07d5347d4a5d2b5efa6a2d62790f30f35ea0eb227e6a3aaa24b1a9546358589
source_summary_hash: 04984e86f1bf52925eb8328a7bc8605f59ab3035f0a5b6880bddf5296d528033
generated_at: '2026-12-17T05:37:33+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: guest accounts enable organizations to extend their security and data
  protection policies to these non-Workspace users
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:33+00:00'
  input_hash: a18594b74cdb1715ab0ce5c89630e35aba3a0f7a6991c06cd2752ce51c51ab3a
---

# Google Workspace Guest Accounts for Collaboration with Non-Workspace Users

The blog announced the general availability of guest accounts, allowing organizations to invite external non-Workspace users through Chat and apply security and data-protection policies across collaboration in Docs, Slides, Drive, Sheets, and Meet. Each guest received a unique account in the host domain and was placed in a dedicated Workspace Guests organizational unit; administrators controlled invitations, lifecycle, and policies such as two-step verification. The organization retained ownership of domain data, while guests could not create or own new Drive files. A November 17, 2026 update stated that the guest-creation API had moved from Beta to general availability.

## Practical use

Administrators could use the post to configure external chat, guest invitations, the dedicated organizational unit, and trusted domains, and to identify guests through the Directory API field is_guest_user; user.list included guests by default. Eligible users invited guests through direct messages or Chat Spaces, and guests registered through an email invitation.

## Evidence and limitations

Availability was limited to the listed Business and Enterprise Starter, Standard, and Plus editions, and guests had limited capabilities. Collaboration with external Workspace users and consumer Google accounts remained unchanged. Trusted domains prevented collaboration with consumer Google accounts, and guests were not automatically provisioned to third-party SAML applications supporting automated user provisioning.

[Source](https://workspaceupdates.googleblog.com/2026/03/introducing-guest-accounts.html)
