---
article_id: 0f3896c2ca6a7d884d77
source_content_hash: b92bb41ac3ad1949aae00d7081b6e98c024a7bfe8d10ec3f988cb147be93928c
source_summary_hash: aabd23e92fb9ac9db80c309a4d851ad296be5d97395be42cc2563cef21fa1de3
generated_at: '2026-11-16T12:42:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: force their users to change their Google password the next time they
  log in
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:06+00:00'
  input_hash: 224104cfaf9b465cba553aeb143bf3afd4dfddd260e7725cf26c4c31ebd343e1
---

# SSO + network mask domains can now force Google password reset on next login

The blog announces an admin control update: customers using third-party identity providers (IdPs) via SAML previously could not enforce the 'Require password change' setting. At that time, SSO domains with a network mask defined could enable it via the Admin console or Admin SDK, forcing users to change their Google password at next login with G Suite or Cloud Identity credentials.

## Practical use

Admins can check applicability under Admin console > Security > Network masks; useful for generating a temporary password that users must change on next login when they sign in with G Suite credentials.

## Evidence and limitations

Only affects domains with both a SAML IdP configured for SSO and a network mask; SSO domains without a network mask keep the option OFF and cannot enable it. Available immediately for Rapid and Scheduled Release domains, all G Suite editions.

[Source](https://workspaceupdates.googleblog.com/2019/05/force-password-reset-3rd-party-identity.html)
