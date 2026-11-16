---
article_id: 772b765dd5cd043a4b38
source_content_hash: 42a231d0c72f95ccd280c7786054d856eac39864f89065ab10d800002d8ee6a1
source_summary_hash: 68b397f4f9a9d55bf246cc4de7b8be1b963ff85ca0987badee68359daf1c722b
generated_at: '2026-11-16T11:42:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re making changes to the terminology that refers to when a Meet
  hardware device is no longer supported
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:51+00:00'
  input_hash: 83591f24b57961f0f58e67b6f298bf08eeb1955889488ce1ae5af47042c73506
---

# Google Meet hardware will use “end of Meet support” instead of AUE

The blog says the Google Meet hardware Help Center will replace Auto-Update Expiration (AUE) with “End of Meet support date.” The Admin console will show “end of Meet support” in device information and fleet overview pages, and CSV exports will rename “eolDate” to “endOfMeetSupportDate.” Support for Intel 10th-generation devices was extended from June 2028 to June 2029, and end users need to take no action.

## Practical use

Admins can update lifecycle documentation, console instructions, and CSV processing scripts, and schedule maintenance or replacement using the revised support dates.

## Evidence and limitations

This is a terminology and date-display update; the blog does not state that support dates for other hardware models changed. It applies to Google Workspace customers with Meet hardware devices, with gradual visibility taking up to 15 days.

[Source](https://workspaceupdates.googleblog.com/2024/01/google-meet-hardware-aue-now-known-as-end-of-meet-support.html)
