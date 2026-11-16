---
article_id: 0c4940bffabc43cc7a44
source_content_hash: 97a6b51956d8bfcee9e499eb97a75029bbc433097e695c88ed0aa83010c396d7
source_summary_hash: 11d1b4e80006a7ae89f24a823bc8a1e68fdb9581b43b0ef30749959a40f8ed98
generated_at: '2026-11-16T13:14:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re adding new security controls that admins can use to protect sensitive
  company data
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:14:52+00:00'
  input_hash: af86e4583160f27377e4f71fba26f8883af75fa6058f4f92e5986d30624e7032
---

# New Data Exfiltration Protections for G Suite Data on iOS Devices

G Suite added iOS management controls that can restrict copying and pasting corporate-account data to other accounts and restrict dragging files from specified apps. At launch, the controls covered Gmail, Drive, Docs, Sheets, and Slides; users could still copy, paste, or drag content from personal accounts into G Suite accounts. The feature was off by default and could be enabled by organizational unit, with supported device-management configurations or an EMM solution.

## Practical use

It helps administrators reduce the risk of corporate data being moved to personal accounts on the same iOS device.

## Evidence and limitations

The post says the feature was available for all domains, but only for G Suite Enterprise, G Suite Enterprise for Education, and Cloud Identity Premium customers. It was unavailable to the listed Basic, Business, Education, Nonprofits, and Cloud Identity Free customers.

[Source](https://workspaceupdates.googleblog.com/2020/04/ios-dxp-data-exfiltration-protection.html)
