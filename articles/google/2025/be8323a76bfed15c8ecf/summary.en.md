---
article_id: be8323a76bfed15c8ecf
source_content_hash: b6166d10a573df3a58e881a2d6db8f126c17cb5069b415ec714265ea0178d9d1
source_summary_hash: c8da9599294d6537ae6f16949018c01204f3fb1da529d4a05e21900d5d182615
generated_at: '2026-11-16T11:39:07+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Starting today, the OAuth consent screen will now let users specify
  which individual OAuth scopes they would like to authorize
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:07+00:00'
  input_hash: d40628d351134cb2adbb91575c261b2f856aadaff015f30877efd3f8eb4922f5
---

# Granular OAuth Consent for Apps Script IDE

Google Apps Script’s OAuth consent screen now lets users authorize only a subset of the requested OAuth scopes. For example, a script requesting Sheets and Forms access can be limited to Sheets. New ScriptApp and AuthorizationInfo methods let developers inspect granted scopes; consent may be requested again for previously unauthorized code, newly required scopes, or revoked access.

## Practical use

Useful for reducing the data access granted to third-party scripts and for handling authorization state programmatically.

## Evidence and limitations

Granular consent is available only for scripts migrated to the V8 runtime and initially applies to Apps Script IDE executions. Existing grants are unchanged; other execution surfaces are planned for later rollout.

[Source](https://workspaceupdates.googleblog.com/2025/01/granular-oauth-consent-in-google-apps-script.html)
