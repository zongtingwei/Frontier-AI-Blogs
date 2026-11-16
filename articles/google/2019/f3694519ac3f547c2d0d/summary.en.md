---
article_id: f3694519ac3f547c2d0d
source_content_hash: c436051e6621cba3075dd7f19c8a1a9c9ad50b909f9960b148174d53695a3dd5
source_summary_hash: 81f98c893a682bd0d9ed892f650b0d386a318f6dd48d354ba80c90877854a719
generated_at: '2026-11-16T12:42:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Rooms will no longer accept two Calendar events that overlap in time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:23+00:00'
  input_hash: 7c5fbdedb639cd70ddf76a5a5efc443defcd9434edef6b7d13fa65d043628b83
---

# Avoid double-booking rooms in Calendar

Blog describes a Calendar behavior change: rooms would no longer accept two Calendar events overlapping in time. Previously, someone with manage permissions could book directly on a room's calendar even if the room had accepted another meeting for that period; afterward, the room would decline the conflicting booking. The change applied only to future bookings, rolled out fully starting April 15, 2019, and was on by default.

## Practical use

Explains the room decline mechanism and two workarounds: handling long room holds with separate sessions, or disabling the auto-responder to manually accept bookings including double bookings.

## Evidence and limitations

Applies only to bookings after the change; existing events are unaffected, and keeping double bookings requires manually turning off the room's auto-responder.

[Source](https://workspaceupdates.googleblog.com/2019/04/avoid-double-booking-rooms-in-calendar.html)
