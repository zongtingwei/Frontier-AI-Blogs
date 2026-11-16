---
article_id: e2886496e4ac51b2ebb1
source_content_hash: faf3906939aed63d03c065c175ade0858b105ee1b847a110b62f4b6a2dd75329
source_summary_hash: 638efd6aee62bfaa4e99dc0420929690ad24e340a2b16f73e44ea057828be721
generated_at: '2026-11-16T12:42:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Android phone's built-in security key for multi-factor authentication
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:36+00:00'
  input_hash: 4f08cffcfba4e22f573b433cf2b3e3eaffbdb8ad2e59d874f678ea03f1d7d5f6
---

# Use an Android Phone as a Security Key for 2-Step Verification

The blog announced a beta allowing the built-in security key on phones running Android 7.0 (Nougat) or later to be used for multi-factor authentication in G Suite as a phishing-resistant primary 2-Step Verification method. Previously the only option against password phishing was a physical security key fob; with this beta, users' existing phones could serve as that security key.

## Practical use

Understand applicability: available to G Suite, Cloud Identity, GCP customers, and personal Google Accounts; requires Android 7.0+ with Google Play Services and works with Bluetooth-enabled Chrome OS, macOS X, or Windows 10 devices using a Chrome browser; if 2-Step Verification or Security Key Enforcement was enabled, the phone option was available by default.

## Evidence and limitations

A beta feature at the time, with full rollout starting April 10, 2019 for Rapid and Scheduled domains; the blog claims improved phishing resistance but provides no quantified effectiveness data.

[Source](https://workspaceupdates.googleblog.com/2019/04/android-phone-security-key-2fa.html)
