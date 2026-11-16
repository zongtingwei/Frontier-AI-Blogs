---
article_id: f4d7b81bc71c52bcd4fe
source_content_hash: 903aa1fe88600e82aec8d4c7d6fedf75e49030ebea79e7a34fe63ce6b4cb704f
source_summary_hash: 1b6033232a4cad88d55b167b5109581676f726151fca3e582ada65796677a512
generated_at: '2026-11-16T12:52:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we’re giving G Suite Business, Enterprise, and Education admins the
  ability to specify the duration
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:52:25+00:00'
  input_hash: 7bdb1fb2147f2b23df4571f96a23a0cdad2d553361264021e58c5b7d4a53fbe7
---

# Controls for Google web session length and 2-step verification frequency

The blog introduces admin controls for setting the duration of Google web sessions, such as four hours, seven days, or infinite; users must re-enter their credentials when the duration ends. Admins can also decide whether to show the “Remember this computer” option or require a 2-step verification challenge every time users enter their passwords.

## Practical use

This helps organizations shorten or extend sessions according to security requirements and centrally control 2-step verification frequency.

## Evidence and limitations

Session settings apply to desktop web sessions and some mobile browser sessions, but not native mobile apps such as Gmail for Android and iOS. They apply only to domains where Google is the Identity Provider; SAML-federated domains were not supported at that time. The settings do not affect users who are not enrolled in 2-step verification.

[Source](https://workspaceupdates.googleblog.com/2018/03/control-session-length.html)
