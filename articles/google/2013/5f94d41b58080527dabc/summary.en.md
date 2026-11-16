---
article_id: 5f94d41b58080527dabc
source_content_hash: ec2e4439720095222ace55b98904247c6640c5f1edbc21cd9becc326b5ad9f5a
source_summary_hash: d1432673c489276d68bd1431cfaa317cc155af488ee9e898ad0252436f4d630b
generated_at: '2026-11-16T12:57:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the attendee list will automatically update as people join or leave
  the group
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:30+00:00'
  input_hash: cd4650afe65214dad9a2efe794f063894fe9acc595b931776a05002e5d6205ec
---

# Calendar Events Update When Google Groups Change

For calendar invitations sent to members of a Google Group, the attendee list would update automatically as people joined or left the group. Joining a group added a user to all of its meetings, while leaving removed those meetings from the user’s calendar; dynamic changes stopped once the event had more than 200 guests.

## Practical use

This is useful for recurring meetings whose participants are maintained through a changing group membership, reducing manual attendee updates.

## Evidence and limitations

Dynamic updates stopped when the total number of guests exceeded 200. The post did not explain synchronization behavior beyond that threshold or identify other exceptions.

[Source](https://workspaceupdates.googleblog.com/2013/11/calendar-events-that-update-when-google.html)
