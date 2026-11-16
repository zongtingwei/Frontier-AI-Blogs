---
article_id: 597129b0463269e9010f
source_content_hash: 557a7aa5a79134834dd817276529d96832525554ec087ecb173eec5cf207c009
source_summary_hash: 2b03d9bd3effdedfc3b3f1cbd7a03fe81118da85aef7066bff0c79542ce72dd9
generated_at: '2026-11-16T11:41:38+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Users may add “second step methods” such as Google Authenticator
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:41:38+00:00'
  input_hash: 9088fa6d60bed8090fe4e77d5af22cf2cd9af3bd31feea1be6d331e1a5d9d27e
---

# Simplified Ways for Workspace Users to Add 2-Step Verification Methods

The blog describes a simplified 2-Step Verification (2SV) setup process: users can add Google Authenticator or hardware security keys before turning on 2SV. Hardware keys can register a FIDO1 credential or create a FIDO2 passkey requiring a local PIN; when users turn off 2SV in their account settings, enrolled second steps are no longer removed automatically, while administrator actions through the Admin console or Admin SDK still remove them.

## Practical use

Admins can use this information to plan 2SV enforcement and offboarding, while users can configure authenticators or security keys before activation.

## Evidence and limitations

This is a product description from the 2024 blog. User-initiated and administrator-initiated 2SV shutdowns have different effects. When the policy allowing passkeys to skip passwords is off, users still need their password with a passkey.

[Source](https://workspaceupdates.googleblog.com/2024/05/updates-for-configuring-two-step-verification-for-your-google-account.html)
