# Avoid double-booking rooms in Calendar

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-04-15

Blog describes a Calendar behavior change: rooms would no longer accept two Calendar events overlapping in time. Previously, someone with manage permissions could book directly on a room's calendar even if the room had accepted another meeting for that period; afterward, the room would decline the conflicting booking. The change applied only to future bookings, rolled out fully starting April 15, 2019, and was on by default.

## Practical use

Explains the room decline mechanism and two workarounds: handling long room holds with separate sessions, or disabling the auto-responder to manually accept bookings including double bookings.

## Evidence and limitations

Applies only to bookings after the change; existing events are unaffected, and keeping double bookings requires manually turning off the room's auto-responder.

[Source](https://workspaceupdates.googleblog.com/2019/04/avoid-double-booking-rooms-in-calendar.html)
