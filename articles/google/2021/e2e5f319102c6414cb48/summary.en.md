---
article_id: e2e5f319102c6414cb48
source_content_hash: f8781294ec8cd913af7d647f550b1434192802b9af65ede8ca81daf37aeada80
source_summary_hash: 9aa01e52ade011a0712e50b05f9a6ce545502e6761c23f8fff5be804163101af
generated_at: '2026-11-16T12:45:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Configure a “Fixed order” pattern where incoming ring group calls will
  ring members
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:33+00:00'
  input_hash: 6769da726b1d87ad7d2e2b7e007a1ee2f44c16c8df46244ee4bceab57df7eb93
---

# Google Voice Ring Groups Add Order and Duration Controls

The blog introduced a “Fixed order” pattern for Google Voice ring groups, allowing incoming calls to ring members in a predetermined sequence, and let administrators change the maximum ringing duration before the unanswered-call behavior, which had previously been fixed at 30 seconds. Fixed order skips members already on a call or using Do Not Disturb, and duration controls also apply to fixed and round-robin patterns.

## Practical use

Useful for larger or role-based call groups that need prioritized routing and a defined wait limit before an unanswered-call action.

## Evidence and limitations

The feature was available only to Workspace and G Suite customers with Google Voice standard or premier licenses, not starter licenses. The blog did not report any change in answer rates.

[Source](https://workspaceupdates.googleblog.com/2021/05/additional-admin-controls-for-google.html)
