---
article_id: b1c40c773ac47884293a
source_content_hash: 606a8dfbdf68e9fed82543c220508cb4830fbad47c90024d3a1970e19be76a44
source_summary_hash: 71e615acf266849aad5ef24cf09a0757e1e84037549ea4c94c8884c5858006d5
generated_at: '2026-11-16T12:57:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This update allows domain admins to enable/disable lock screen widgets
  through the control panel
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:37+00:00'
  input_hash: 26ebb5d989c9c37504c792a00f93bc5157b4d02b6779b2eeffa4805178e90a07
---

# Manage Lock Screen Widgets with Google Apps Device Policy

The blog announced that domain administrators could enable or disable Android 4.2-and-later lock screen widgets from the control panel. These widgets let users view recent Gmail messages, Calendar entries, and other app content without unlocking the device, but the security setting required Google Apps Device Policy version 4.13 or later. Widgets were disabled by default, and existing widgets disappeared when the setting required it.

## Practical use

Useful for administrators who need centralized control over whether email, calendar, and other app content appears on device lock screens across Google Apps for Business, Government, and Education editions.

## Evidence and limitations

This was a historical Google Apps update and applied to supported Android 4.2-or-later devices using the specified Device Policy version; the blog did not describe support for other mobile platforms.

[Source](https://workspaceupdates.googleblog.com/2012/12/control-lock-screen-widgets-through.html)
