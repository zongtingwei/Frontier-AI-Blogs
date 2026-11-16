---
article_id: b5027902f6105439c928
source_content_hash: d4a1b23510d82ef058766e917ff1255ff5b7e047d64d60764232ee5f45fbe3d8
source_summary_hash: 78716cb4615728923951a8e3798a24a26567ea6963d6814b4cbfd95f5686b43c
generated_at: '2026-11-16T11:33:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the system intelligently waits for the device to become inactive before
  initiating the restart.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:33+00:00'
  input_hash: 5ee272bafc1d98ec6c248e4b176281394ffa2328e4148c493eb6c68aebaf9829
---

# Google Meet hardware adds a reboot-when-idle option

The blog introduced a “Reboot when the device becomes idle” option in the Google Meet hardware Admin console that queues a restart until all user activity has stopped, while retaining an immediate reboot option that can interrupt ongoing activity. Devices connected to Meet, interoperability, or livestream calls, presenting through HDMI, or running add-on activities such as whiteboarding count as in use; the announcement scheduled a gradual rollout to all Workspace customers with Meet hardware starting January 20, 2026, taking up to 15 days.

## Practical use

Helps administrators plan remote device maintenance and explicitly choose between waiting for activity to end and forcing an immediate restart.

## Evidence and limitations

The feature applies to Google Meet hardware and has no end-user setting; the source provides no measurements of restart waiting times or actual reductions in interruptions.

[Source](https://workspaceupdates.googleblog.com/2026/01/google-meet-hardware-reboot-when-idle.html)
