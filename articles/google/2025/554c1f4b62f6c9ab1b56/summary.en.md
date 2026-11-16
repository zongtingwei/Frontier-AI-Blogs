---
article_id: 554c1f4b62f6c9ab1b56
source_content_hash: 74cd72edf2e0917454479cd8198be7e1d2e83cde68b64ae6726f71b9eba1bb89
source_summary_hash: bce5caebf49e12c4ddb486dcb23e6a4b59e362ad2707baacc679bfc4f1c88ce2
generated_at: '2026-11-16T12:46:00+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re improving the granularity of Google Meet hardware Admin log events
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:46:00+00:00'
  input_hash: 4c1584dcdd3d56ebc3f02e0d8e8deacf28f1abb428c9f3d0c2d4de638074d3e7
---

# Google Meet Hardware Admin Logs Gain More Granular Information

The blog describes more granular Google Meet hardware Admin log events and replaces the “HANGOUTS DEVICE SETTING” category with “GOOGLE MEET HARDWARE.” Changes to device lifecycle state, organizational-unit membership, properties, bulk actions, and commands will be logged under the new event type, with fields such as device ID, serial-number resource IDs, device type, actions, and setting names.

## Practical use

Administrators can use the expanded audit trail to track Meet hardware changes, troubleshoot issues, and update log filters, scripts, or rules. The new event filter became visible in the interface on July 7, 2025, and administrators could use the transition period to update scripts or rules.

## Evidence and limitations

“Chromebox for meetings Device Setting Change” will move to “APPLICATION SETTING” in a later launch. After the new filter appears, data remains under “Hangouts Device Settings” temporarily and begins appearing under the new events on July 21, 2025. Some fields are hidden by default and require Manage columns.

[Source](https://workspaceupdates.googleblog.com/2025/07/google-meet-hardware-admin-log-event-improvements.html)
