---
article_id: e6577ae1de080b5ab583
source_content_hash: 0ecbdaa68675d07b96be5cba1073a07772a3d7631d384996faf557587714238c
source_summary_hash: f8f5ac246fd3a2a28fad812c51757d259a81316a92662d193ddb2004b0b59278
generated_at: '2026-11-16T12:43:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’re now adding SAML integration for 11 additional applications
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:21+00:00'
  input_hash: 57c29b8df42ffd0cee23953b4dd9b6acac3fff084d6c0b142e211ffb0c64ac71
---

# Eleven Third-Party Apps Added to the G Suite Pre-Integrated SAML Apps Catalog

The blog noted that G Suite SSO supports OpenID Connect and SAML, that the catalog already had over 800 pre-integrated SSO apps, and announced SAML integration for 11 additional applications: &frankly, Bonusly, HelloSign, Salsify, Sequr, Small Improvements, SpaceIQ, StatusHub, Symantec Web Security Service (WSS), ThousandEyes, and PurelyHR. Pre-integrated apps are easier to install than “Custom SAML Applications,” which remain available for any SAML-capable third-party app.

## Practical use

Helps admins determine whether a target app can use pre-integrated SSO directly or requires a custom SAML app configuration.

## Evidence and limitations

Published December 2017, admin-only impact, gradual rollout (potentially over 3 days) across all G Suite editions; the app list reflects the catalog at that time, not its current state.

[Source](https://workspaceupdates.googleblog.com/2017/12/eleven-third-party-applications-added.html)
