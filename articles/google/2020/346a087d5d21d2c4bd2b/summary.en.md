---
article_id: 346a087d5d21d2c4bd2b
source_content_hash: 53c99267d5be3f14fa919b71f595d56c9f2c5ea59041fa7e4f77b6be12c9d108
source_summary_hash: c57ff234828cba039f5d2c28f2da733ca610c9e53b623de97bca5040910f849d
generated_at: '2026-11-16T12:41:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Add service accounts from primary and secondary domains without turning
  the “Allow external members in the group” setting on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:16+00:00'
  input_hash: 32bb24b24d1c5722e49ad544162df4cf5844ab20124940dabe1bd8f362372478
---

# Adding Support for Service Accounts in Google Groups

The blog announced full beta support for service accounts in Groups: service accounts from primary and secondary domains can be added without enabling the "Allow external members" setting; the service account member type is shown on the Groups page and audit logs in the Admin console; and membership can be added, removed, and managed via the Admin console and the Cloud Identity Groups API. This builds on the Cloud Identity Groups API beta and service account use without domain-wide delegation, and does not affect Admin SDK Group APIs.

## Practical use

Admins and developers can use service accounts with Groups to automate user management, manage migrations, and integrate G Suite with other apps and tools without domain-wide delegation.

## Evidence and limitations

Beta stage, aimed at admins and developers with no end-user impact; Google notes the feature does not affect Admin SDK Group APIs.

[Source](https://workspaceupdates.googleblog.com/2020/08/service-accounts-in-google-groups-beta.html)
