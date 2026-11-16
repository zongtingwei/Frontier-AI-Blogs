---
article_id: d5d2e534c08fb30822a3
source_content_hash: 26e385d69613f5b907ebf6ee90284de94ec8aed8b24a2c4f20922e92ce82ed9e
source_summary_hash: 3d2d19a94fbb753658d236ccc9d6f65eb821e66aa1c0a20f09268fdbeb216f44
generated_at: '2026-11-16T12:53:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: control access to SAML apps based on the user, the device
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:41+00:00'
  input_hash: c7f0ff2674205d1f4902da8f92aa219de291287a14312b246eb919be1358227b
---

# Context-Aware Access for SAML apps available in beta

The blog announces an open beta of Context-Aware Access (CAA) that lets admins create granular access policies for SAML apps based on attributes including user, location, device security status, and IP address. It requires Google as the primary identity provider (IdP) and works with pre-integrated or custom SAML apps. Unlike CAA for G Suite, context for SAML apps is evaluated only at sign-in time, not continuously during the session.

## Practical use

Helps enterprise admins restrict access to third-party SAML apps, e.g., allowing CRM access only on the corporate network, cloud storage access only with encrypted devices, or limiting certain apps to specific countries, reducing unintended access risk.

## Evidence and limitations

Available only to G Suite Enterprise, G Suite Enterprise for Education, Cloud Identity Premium, and Drive Enterprise customers; CAA for SAML is enforced only at sign-in and cannot continuously evaluate context during use. The information reflects the status described in the April 2020 official blog.

[Source](https://workspaceupdates.googleblog.com/2020/04/context-aware-access-SAML-apps-google.html)
