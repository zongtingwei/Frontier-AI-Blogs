---
article_id: 4d584a83635759fc9987
source_content_hash: 33cf8c0842e62c8ecfc3c65a42a9081a120abe54a9ce20420e0e98757bac03dc
source_summary_hash: e643eba2861404df7df7e937582f70100e00ff0b5db8392afe4b23fadaf7c662
generated_at: '2026-11-16T11:31:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: by permitting transfers between users in the same organization without
  sending emails or requiring confirmation from the recipient.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:38+00:00'
  input_hash: bfa74e24788f6f136822a5738597894bc7525238c23948b65896b68afa62870e
---

# Calendar API adds secondary calendar ownership transfers and organization filtering

The blog introduced two Calendar API enhancements: administrators could transfer specific secondary calendars between users in the same organization without sending emails or requiring recipient confirmation, while an organization filter could be combined with user lists and the dataOwner field to inventory ownership ahead of changes tying secondary calendar lifecycles to their owners. Both features were announced for all Workspace customers, with gradual rollouts scheduled to begin June 18, 2026, for the transfer API and July 6 for the organization filter, each taking up to 15 days to become visible.

## Practical use

Administrators can use these capabilities to script secondary calendar inventories and targeted transfers, checking ownership and arranging reassignment before deleting users.

## Evidence and limitations

Transfers are limited to secondary calendars within the same organization; the source does not describe support for cross-organization transfers or primary calendars, and the organization filter and transfer API had different rollout dates.

[Source](https://workspaceupdates.googleblog.com/2026/06/secondary-calendar-management-API.html)
