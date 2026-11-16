---
article_id: 25bf92db560aa782f7a7
source_content_hash: b6c4d24a262f3fd525d7533d26d08f418218c594dc0b93239bdf840afe6cac52
source_summary_hash: 579e3d5718a34d70a243137301604a777c6cd2f5d76cfa22e0456ba75918646f
generated_at: '2026-11-16T11:51:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: configure and send group membership information as part of SAML responses
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:40+00:00'
  input_hash: 08dfe7fa2df60a989f78d239fdfdaa7e9faf31168dd12aefa367675b20e9a88c
---

# Send group membership information in outbound SAML responses

Administrators can now configure SSO to send group membership information as part of SAML responses when users sign in to applications through SAML SSO. Applications can use these attributes to assess authorization and implement other business logic, while the existing ability to send user attributes remains configurable.

## Practical use

This is useful for application authorization, access control, and workflow decisions based on group membership.

## Evidence and limitations

Administrators must configure group membership mapping and SAML SSO; there is no direct end-user impact. The blog says the feature began a gradual rollout on May 23, 2022.

[Source](https://workspaceupdates.googleblog.com/2022/05/group-membership-info-outbound-saml-responses.html)
