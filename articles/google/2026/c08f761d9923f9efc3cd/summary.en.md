---
article_id: c08f761d9923f9efc3cd
source_content_hash: 0514dde08d6a0dfafc705d65b5d12b6de1f4c2754bb6b926e4d6c43ab868639a
source_summary_hash: 7dddab3a364e3a867da3adb1061219e70149c590938c0c8d271087be6848e842
generated_at: '2026-11-16T11:33:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: With this new feature, users can now choose the specific data that
  the app can access.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:32+00:00'
  input_hash: 2688d1aff191427199eeae8e6620ac1fd873870419784996ae2517610470281a
---

# Google Chat expands granular OAuth consent to all Apps Script app types

The blog announced that granular OAuth consent would expand to all Chat apps using Apps Script, beyond those built as Workspace add-ons, starting January 20, 2026, with a gradual rollout taking up to 15 days. OAuth authorization is required when an app accesses user data or acts on a user's behalf, and the new screen lets users select the specific data an app can access; developers were directed to documentation on handling granular consent.

## Practical use

Useful for reviewing how Chat apps handle selective user consent and adapting authorization flows and related implementation.

## Evidence and limitations

The new screen applies only to new OAuth scope grants; existing grants are unaffected, and users of previously authorized apps need take no action. There is no administrator control for the feature.

[Source](https://workspaceupdates.googleblog.com/2026/01/granular-oauth-consent-google-chat-apps.html)
