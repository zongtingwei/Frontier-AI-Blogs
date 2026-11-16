---
article_id: 697680065f85a6f526d8
source_content_hash: 8974b1d4dd271e19f574807fea890aeeda220b5cd6a0f12ef74757441c1ddbe6
source_summary_hash: acccb8cad66799f13af395598aa61da9fce3aa2c719036294e4f2ee95b55c144
generated_at: '2026-11-16T11:34:49+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: space owners and managers can now further restrict access by disabling
  the "request to join" option.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:52+00:00'
  input_hash: 39b066332c1d69977aebf3a19f6ea9d283815f1984f50d57614ed970f17b4d3a
---

# Google Chat spaces can disable requests to join

The blog introduced a Google Chat space permission setting: previously, users without access could follow a space link and request to join, but space owners and managers could now disable “Allow requests to join” to prevent such requests. The feature was listed for all Google Workspace customers and personal Google accounts and was controlled in space settings, with no organization administrator control. The two dates in the rollout schedule had an apparent chronological inconsistency.

## Practical use

Useful for restricted spaces that do not want incoming membership requests, allowing space owners and managers to disable the request option for link visitors.

## Evidence and limitations

The update controls the request-to-join option; the post did not state that it changes existing members’ permissions or other invitation workflows. Rapid Release was dated December 1, 2025, while Scheduled Release was dated January 7, 2025. This inconsistency should be retained rather than silently changing the year.

[Source](https://workspaceupdates.googleblog.com/2025/12/control-request-to-join-google-chat-spaces.html)
