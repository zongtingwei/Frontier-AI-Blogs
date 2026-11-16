---
article_id: a6482226beead1bf47b2
source_content_hash: e818d633f6651b6f32c426121989767e45fca9848c15552caf49c6ff6d83fd77
source_summary_hash: e8003bab6ebee9fa1c5e33b7c4e0b0b3942c5b76619597a3fd0cc60776258382
generated_at: '2026-11-16T13:18:50+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When enabled, the user must be signed into a Google account or validate
  their email address using a PIN code
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:18:50+00:00'
  input_hash: c8385db05ddf8396627e41b44d398456dffe631db5cf65171503721f5bb0448a
---

# Require email verification for Google Calendar appointments

Google Calendar appointment scheduling can now require users to verify their email before booking. When enabled, users must either be signed in to a Google account or validate their email with a PIN code; the setting is off by default and is saved for new appointment scheduling series.

## Practical use

Useful for reducing potentially malicious bookings and confirming the email identity of people making appointments. Users can enable it in appointment scheduling settings.

## Evidence and limitations

There is no administrator control, and the setting is disabled by default. Availability is limited to the listed Google Workspace and legacy G Suite editions; Essentials, Business Starter, Frontline, and some legacy plans are excluded.

[Source](https://workspaceupdates.googleblog.com/2022/05/email-verification-for-booking-appointments-google-calendar.html)
