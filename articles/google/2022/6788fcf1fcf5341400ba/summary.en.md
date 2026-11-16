---
article_id: 6788fcf1fcf5341400ba
source_content_hash: 6bafc4f7ec9c64294bff4e6ef9e6b20636291ef2943557bef98167c81d66236b
source_summary_hash: 9eb85bbeadd6d822a31685279c53cc5b340bf14dfea121b4ce5c288d8eaffb7f
generated_at: '2026-11-16T11:47:31+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Google will evaluate the session attempting the action, and if it’s
  deemed risky, it will be challenged
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:31+00:00'
  input_hash: ac30f3b4fa2c4a2cd83b70a4d474afe015983c56999b4479c69023cb0ed41583
---

# Stronger Verification for Sensitive Google Workspace Account Actions

The blog introduces a “Verify it’s You” challenge for high-risk account actions. Google evaluates the session performing the action and, if it is considered risky, requires a trusted second factor such as a 2-step verification code; challenge attempts are logged as audit events for administrator investigation.

## Practical use

The mechanism can block sensitive settings changes after an account takeover and give administrators an audit trail. Administrators can also temporarily turn off login challenges for ten minutes under Users > UserName > Security.

## Evidence and limitations

The feature supports only actions within Google products for users who use Google as their identity provider; SAML users are not supported. Temporary disabling should be used only after establishing credible contact with the user, and the description reflects the rollout at that time.

[Source](https://workspaceupdates.googleblog.com/2022/08/stronger-protection-for-sensitive-account-actions.html)
