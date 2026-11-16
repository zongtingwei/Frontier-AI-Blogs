---
article_id: 272ecc6a86ea782e723f
source_content_hash: badc9e8e900d1ccc64e96184f743941b56d488c2d855592d165f41033e7ef7ee
source_summary_hash: cdaa5e57299ce3a0f20bfaa6f69de75716e96e4ecb121d83c99f15c638104010
generated_at: '2026-11-16T12:54:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: suggest rooms for your meetings based on the locations of the guests
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:03+00:00'
  input_hash: 9e17a52ad53195563484539ba3ab5077bc24da808040c8b93ba27f5ee29974df
---

# Google Calendar Rolls Out Automatic Meeting Room Suggestions

The blog announces Google Calendar's automatic room suggestion feature, powered by Google AI: in a new booking tab, it suggests available rooms for each attendee based on their building and floor location, previous booking history, audio/video equipment needs, and room capacity. Prerequisites are admin-entered building and floor information for meeting rooms and users' main work locations set. Admins can set locations via GCDS or the Directory API, let employees set their own, or have Calendar infer locations from booking behavior.

## Practical use

Admins can learn the setup steps to enable automatic room suggestions (entering room details and work locations), and meeting organizers can book courtesy rooms for guests across locations. The feature applied to all G Suite editions with full rollout in 1–3 days.

## Evidence and limitations

The feature depends on admins pre-entering building/floor and user work location data; suggestions rely on booking history and behavioral inference, so location inference carries uncertainty.

[Source](https://workspaceupdates.googleblog.com/2018/07/let-google-calendar-intelligently.html)
