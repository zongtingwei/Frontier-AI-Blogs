---
article_id: b80dfc68e28429c5cad5
source_content_hash: e42eaa72061a4110505c8d11a892fe690b5da081b2a046f80a897eab144ef169
source_summary_hash: f28849cd5ac1cae9d2b45276084f087d379ec923a8ae71dc8a32d1b0544bb648
generated_at: '2026-11-16T12:44:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: view ‘authorize’ and ‘revoke’ events for OAuth tokens within the Admin
  console
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:41+00:00'
  input_hash: 3b581f365fb06cd1a74c3e753f95356394c37d0a3ab183851b8ef580991d4995
---

# Increased visibility and control with OAuth token audit reporting

This blog post introduces a November 2014 Google Apps launch of a new OAuth token audit report, letting admins view 'authorize' and 'revoke' events for OAuth tokens in the Admin console Reports section and the Reports API; previously they could only review the current token state without change logs. Admins could use the report to see what apps users installed, revoke access via the security tab, set up push notifications for events via the Reports API, and revoke data grants with the Directory API.

## Practical use

Helps domain admins audit third-party app OAuth authorizations and revocations, set up event alerts, and revoke grants as needed, improving oversight of third-party app access.

## Evidence and limitations

A historical feature launch from 2014; the paths and API names reflect that blog's era, with the entry point at Reports -> Audit -> Token.

[Source](https://workspaceupdates.googleblog.com/2014/11/increased-visibility-and-control-with.html)
