---
article_id: 4baf6b4124d7162bb776
source_content_hash: c45a11e3a12816aac13e5116a01fc7bb5294c0750ba09025f1eca64eac75fb61
source_summary_hash: aeef8caf2122bef226aab597d5fb245ffd7139598aa2c38ca4bb5950a41593ce
generated_at: '2026-11-16T12:48:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When a user joins a Google Group, they’ll now receive an email listing
  the shared calendars they can access
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:25+00:00'
  input_hash: c3034b98c24b42b470aa5ca715093f4d0ad204f77c9a7ad6a9dd2ba3f803bc17
---

# Automatically discover shared calendars linked to a Google Group

When a user joined a Google Group with shared calendars, the user would typically receive an email within an hour listing the calendars accessible through group membership. The user could add those calendars to the calendar list with one click. This reduced the need for new members to search for relevant calendars or for existing members to share them manually. No email was sent when a group had more than 100 shared calendars.

## Practical use

Useful for team onboarding because new members can discover project, department, or team calendars granted through group membership.

## Evidence and limitations

The notification was sent by default and had no admin control. Groups with more than 100 shared calendars did not generate the email, and the blog described no other filtering or sorting behavior.

[Source](https://workspaceupdates.googleblog.com/2020/07/automatically-see-shared-calendars.html)
