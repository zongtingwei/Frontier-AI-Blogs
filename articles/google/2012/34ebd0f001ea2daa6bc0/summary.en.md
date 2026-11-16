---
article_id: 34ebd0f001ea2daa6bc0
source_content_hash: d0983fd621cf86f41bc2c6e594a220bf84a0d9b239fb14f5f729071e14573a10
source_summary_hash: 7f685cf68d75a58020bd5f17a86f648940dc74769b5cc865114fb7c03e1c8c4e
generated_at: '2026-11-16T12:57:42+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This setting provides added security against session hijacking and
  user impersonation.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:42+00:00'
  input_hash: 733a5c10fe5cb0b288900381bc7fb3b066cb58299468ce05ddbf9a475b957e9c
---

# Enforce SSL on the Contacts APIs

The blog announces that Google Apps administrators can enforce SSL connections for the Contacts APIs through a control-panel setting, adding protection against session hijacking and user impersonation. The setting affects the Contacts API, Domain Shared Contacts API, and Google Apps Profiles API; it was off by default, with a plan at the time to enable it gradually based on legacy application activity.

## Practical use

Useful for improving transport security for contacts-related APIs while checking compatibility with legacy contacts applications before enforcement.

## Evidence and limitations

The setting was off by default because some widely used legacy contacts applications did not support SSL. The planned later enablement was a statement of intent at the time, and the source does not report the actual outcome.

[Source](https://workspaceupdates.googleblog.com/2012/12/enforce-ssl-on-contacts-apis.html)
