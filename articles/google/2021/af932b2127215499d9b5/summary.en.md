---
article_id: af932b2127215499d9b5
source_content_hash: 0b905781e056e47f154ccd59bc657038d1552ab64a1f5a5395ee2a7d6e6b7608
source_summary_hash: a0cfc46064651fd478fb5491f4d95a1ae45b9825ec881a1614a0a2c2117a653d
generated_at: '2026-11-16T11:53:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: consolidated all login related audit events to a single location within
  the Workspace Admin Console
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:53:04+00:00'
  input_hash: 5f2bcb7083ae77c86e125a72abdc63e6e7cc284e32f8f41739161b3c1ad5992f
---

# Login-Related Audit Events Consolidated in the Admin Console

The blog announces that all login-related audit events are consolidated in one place in the Workspace Admin Console under Reports > Audit Log > Login, covering two-step verification and Advanced Protection enrollment/disablement, password changes, recovery question/phone/email changes, and out-of-domain email forwarding enablement. Login events are also viewable via the Reports API, and Enterprise Plus and Education Plus Super Admins can use the security investigation tool for more detail and action on suspicious logins.

## Practical use

Admins can audit critical account security actions from a single location instead of switching between console areas, and can automate viewing login events via the Reports API.

## Evidence and limitations

Describes audit functionality and availability as of the March 2021 launch only; the security investigation tool is limited to Super Admins on Enterprise Plus and Education Plus editions.

[Source](https://workspaceupdates.googleblog.com/2021/03/login-related-events-consolidated-within-admin-console.html)
