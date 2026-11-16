---
article_id: f8aeea112996fc6deb0a
source_content_hash: 5bf3bec99aba8c5184901b9f94111aae843853c2b80dcc26927e3746f4c5e468
source_summary_hash: fa4952134e7a15dcd0bc6be09f4d8bf09ce9cf67c008040cf3e11e41c5cbeca2
generated_at: '2026-11-16T11:34:53+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When a new secondary calendar is created, the creator becomes the calendar
  owner.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:57+00:00'
  input_hash: d3b56ff23dc51b1128e68cea53689a8091a90d4c203bdbd71f6af49550f68683
---

# Google Calendar Introduces Dedicated Owners and Ownership Transfers for Secondary Calendars

The blog described plans to give each secondary calendar a single owner: creators would own new calendars, existing calendars would receive owners based on permissions, and calendars would inherit their owners' organizational policies. Users and administrators could transfer ownership within the same organization through Calendar settings or the Admin console; APIs could retrieve the owner, only the owner could delete the calendar, and the owner's access could not be downgraded while they retained ownership. The original announcement described the feature as enabled by default and not disableable, but a March 31, 2026 update pointed to subsequent changes in details and timelines.

## Practical use

This helps explain calendar accountability, handover processes when employees leave or change teams, and approaches to querying ownership through APIs.

## Evidence and limitations

The original announcement covered all Workspace customers and personal accounts and scheduled an extended Workspace-domain rollout from December 3, 2025, potentially taking longer than 15 days. The supplied text does not include the subsequent announcement, so it cannot establish the revised rules or timeline.

[Source](https://workspaceupdates.googleblog.com/2025/11/secondary-calendar-management-with-dedicated-owners.html)
