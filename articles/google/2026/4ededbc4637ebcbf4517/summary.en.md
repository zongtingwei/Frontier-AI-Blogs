---
article_id: 4ededbc4637ebcbf4517
source_content_hash: 0335ec599044a4851b737e9987d2ea600598d5c97ca68f70c0a6c03c22391e6e
source_summary_hash: c9b92770aec4f64466c60028fdd28d3d201283396b81f2eab8941722e73847f9
generated_at: '2026-11-16T11:08:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: secondary calendars will now follow the lifecycle of their owner
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:42+00:00'
  input_hash: 2c177157aac8c686633116450709d097d88b772d0acd69c9c2f900471d1b3d77
---

# Secondary calendars will now follow the lifecycle of their owner

Google announced rolling out secondary calendar lifecycle changes for non-personal Workspace accounts: when a user account is deleted, secondary calendars owned by that user will be deleted as well, and when a user is suspended, their owned secondary calendars will be suspended, matching primary calendar behavior. To preserve a secondary calendar, ownership must be transferred to a new user before the original owner's account is deleted or suspended. Google states this strengthens organizational data governance by tying every secondary calendar to a valid owner.

## Practical use

Helps admins plan account deletion or suspension workflows, transferring secondary calendars via the admin console or Calendar API; end users can transfer in Calendar Settings.

## Evidence and limitations

Per the official report, extended rollout (potentially longer than 15 days) to Rapid Release and Scheduled Release domains started October 5, 2026, available to all Google Workspace customers and Workspace Individual subscribers.

[Source](https://workspaceupdates.googleblog.com/2026/10/secondary-calendars-will-now-follow-the-lifecycle-of-their-owner.html)
