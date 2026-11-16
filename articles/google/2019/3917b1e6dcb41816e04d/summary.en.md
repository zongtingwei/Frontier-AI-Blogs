---
article_id: 3917b1e6dcb41816e04d
source_content_hash: ff83861abdcf883c7cb317ad9918abd018ac02c107ff2eff25be5f08e9e4d130
source_summary_hash: 1ca7334889f4b33376a78fdbf54b283a53b09e7a7be7d3295924f7f5ec732362
generated_at: '2026-11-16T12:52:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: set a fixed session duration for specific apps and services
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:52:25+00:00'
  input_hash: 3f73c7aff470fd3fa6231e1b950ab0d2b79a4b7a75b30196fe815c1c573d88c3
---

# Session length controls for Google Cloud Console and gcloud CLI (beta)

The blog announced a public beta letting G Suite, GCP, and Cloud Identity admins set a fixed session duration for the Cloud Console, the gcloud command-line tool, and other apps requiring Cloud admin scopes, after which users must re-authenticate. Settings can be customized per organizational unit, found at Admin console > Security > Google Cloud session control (Beta), and are OFF by default.

## Practical use

Admins can enforce re-authentication on a fixed schedule to reduce the risk of sensitive data exposure if a device is compromised; options include predefined or custom durations and requiring a password or a security key.

## Evidence and limitations

Admin-only configuration; the control is fixed-time, not activity-based (no idle detection); with third-party SAML identity providers, users may be transparently reauthenticated if their IdP session is valid; affected mobile apps may not work properly; the rollout was then expected to finish by October 11, 2019.

[Source](https://workspaceupdates.googleblog.com/2019/09/session-length-for-google-cloud-console-login.html)
