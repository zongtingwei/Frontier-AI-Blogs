---
article_id: 1d753666702010d18b1c
source_content_hash: f95cdf017916685eda0441fc352d80fbbd78644d6a528ba156c0321d9dcd24af
source_summary_hash: 3d5ae87d7e54c935a5a0a5a1e9a219f4a4d1ef56614b5655ff52c810eb1e331d
generated_at: '2026-11-16T12:57:07+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Now when we detect a suspicious login, users will be prompted to verify
  their identity by entering their phone number
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:07+00:00'
  input_hash: 1acf90fd2e7c3cc263882a9de430c46ed9c5af45e7492b5dca743254e73fa2ed
---

# Identity Verification to Keep Accounts Safe

The blog describes an account-protection feature for suspicious logins: even if someone has a username and password, the user may be asked to verify identity by entering a phone number; users without a phone number set up will see an option to add one. Users with 2-Step Verification enabled are unaffected, while users signing in through SSO may see the setup prompt but will not be challenged at that time; the feature was to roll out gradually to Rapid and Scheduled release domains.

## Practical use

The feature adds phone-based identity verification after a suspicious login is detected, helping reduce the risk of account hijacking.

## Evidence and limitations

This was a gradual rollout described at the time, and verification depends on a phone number. Users could skip setup but might be asked to add the number later. The original text provides no interception, false-positive, or security-effect measurements.

[Source](https://workspaceupdates.googleblog.com/2014/05/identity-verification-to-keep-your.html)
