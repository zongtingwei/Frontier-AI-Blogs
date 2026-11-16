---
article_id: 88dea81a76542d79a0e0
source_content_hash: 081be255ae85f922f2f0565273b9fac29f163c8b8e3ce503129bb52765ef2013
source_summary_hash: 2b0c55ba2817deb2d3464e7c0759c9aac7b8d71263a5f01956e45f8e299f32f7
generated_at: '2026-11-16T12:44:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: On October 1, 2022, Microsoft will begin to remove the ability to use
  Basic authentication in Exchange Online
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:40+00:00'
  input_hash: 9d2f1126ad7be7ed60d384093144a30eed83dda2aef7c37e13b5f7e1c2254e60
---

# Upgrade Calendar Interop to OAuth 2.0

The blog states that Microsoft would begin removing Basic authentication for Exchange Web Services in Exchange Online on October 1, 2022, affecting Workspace customers using Calendar Interop with Microsoft 365 Basic authentication. To continue Calendar Interop, administrators needed to upgrade to OAuth 2.0 before that date. Calendar Interop lets Microsoft Exchange and Google Calendar users view availability and calendar resources such as meeting rooms across both systems.

## Practical use

Administrators using Microsoft 365 Exchange Online with Google Calendar interoperability could use this notice to schedule OAuth 2.0 configuration and migration checks, following the Help Center steps.

## Evidence and limitations

The change affected only Microsoft Exchange Online (Microsoft 365) implementations; organizations using on-premises Exchange did not need to act. End users had no setting for this feature, and the notice applied specifically to Calendar Interop using Basic authentication.

[Source](https://workspaceupdates.googleblog.com/2022/08/upgrade-to-oauth-2.0-to-continue-using-calendar-interop-october-1-2022.html)
