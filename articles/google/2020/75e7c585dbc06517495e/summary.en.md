---
article_id: 75e7c585dbc06517495e
source_content_hash: 7adf29e25ab9742e50792b20b75e661044ae5ec02bb599ee5e69c54c32bf405e
source_summary_hash: a17535044bd4a9aa16c4f232bb1900eea6924f382e3adf29c3743e8a6125b8a8
generated_at: '2026-11-16T12:49:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re making it possible to issue digital certificates to iOS
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:04+00:00'
  input_hash: 3b5b1c1c1673ee759dc4332cbe0802d8ce3726be53e817128fa21e90a96bbb67
---

# Distribute certificates to mobile devices through MDM

The blog described issuing digital certificates to iOS and Android devices through Google Endpoint Management using an on-premises connector, allowing secure access even when devices were not connected to the corporate network. The certificates could identify and authenticate mobile devices for resources such as G Suite and enterprise Wi-Fi; at that time the feature was for G Suite Enterprise, G Suite Enterprise for Education, and Cloud Identity Premium customers.

## Practical use

Administrators could distribute identity credentials to remote or newly deployed mobile devices so they could access enterprise applications and network resources.

## Evidence and limitations

The feature required the Google Endpoint Management on-premises connector and was unavailable to G Suite Basic, Business, Education, Nonprofits, and Cloud Identity Free customers; the post reported no authentication-success or security-effect measurements.

[Source](https://workspaceupdates.googleblog.com/2020/05/distribute-mobile-device-certificates-mdm.html)
