---
article_id: f0a5dbf6321c5a31f906
source_content_hash: eb8a5b73d3d44bff652f6d219cfd06c8ccf6f23bd7f3f5bb50ac82feb78b8b10
source_summary_hash: d9ecafa46f6900410a6ef94818cab49927a507f024b9407aa9b97bc748523a40
generated_at: '2026-11-16T13:12:42+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Traditionally, you could do this with help from Google Support
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:12:42+00:00'
  input_hash: 2959b0945e82e3caeb1504abd654d91668ce2607192ec6f66fd44e4935cc7552
---

# Easily create, delete, and rotate the X.509 certificates used with your SAML apps

The blog announces self-service management of X.509 certificates for SAML applications in the Admin console. Administrators can view certificates in use, identify those nearing expiration, create new certificates, and assign them to applications. Certificates are associated with SAML applications when first installed and have a five-year lifetime; after expiration, users cannot sign in to the associated application through SAML-based SSO. Only super admins can view expiration status and take action.

## Practical use

Administrators can rotate certificates directly when they are nearing expiration or may have been compromised, reducing reliance on Google Support and helping prevent SAML sign-in interruptions.

## Evidence and limitations

Only super admins can view expiration status and manage certificates; the feature targets administrators and uses a gradual rollout. The source does not describe downtime, notifications, or rollback behavior during rotation.

[Source](https://workspaceupdates.googleblog.com/2017/08/easily-create-delete-and-rotate-x509.html)
