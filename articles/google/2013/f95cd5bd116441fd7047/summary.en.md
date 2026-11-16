---
article_id: f95cd5bd116441fd7047
source_content_hash: 1ddd4c41cb1297fc789ca1dee6fa73cf6d609978bcba904e01184d78a6f6e64c
source_summary_hash: aa7858808cd1e5c6eeeb2c0272b6fda1e6c80bd37c9111faf27a94743f8e3b32
generated_at: '2026-11-16T12:45:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: groups stop dynamically changing when the total number of guests in
  the event crosses 200
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:15+00:00'
  input_hash: 04587e5714b2d960753ca75e9c1ac3770b7b00f5becdcd2d6096b9056719e40f
---

# Calendar events update automatically when Google Groups change

The blog announced that Calendar invitations sent to members of a Google Group would automatically update the attendee list as people join or leave: joining a group adds all its meetings, and leaving removes them from the calendar. Dynamic group updating stops when total event guests exceed 200.

## Practical use

Helps admins understand group-based meeting management and the 200-guest limit, useful for planning invitations for large events.

## Evidence and limitations

Applied to the Scheduled release track and Business, Education, and Government editions; as described in December 2013, dynamic updating stops beyond 200 guests.

[Source](https://workspaceupdates.googleblog.com/2013/12/scheduled-release-calendar-events-that.html)
