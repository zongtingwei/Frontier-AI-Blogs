---
article_id: d9154135ada5e7257a82
source_content_hash: 9d3abae60df7ea03b87623e71c9a48c36ff5d0cf3d7061a25d06e543cd7e756a
source_summary_hash: ae99af70455a2ffe7a92506722ab37688fb5b4b7ca1919677b0abb57225d9f95
generated_at: '2026-11-16T13:13:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Starting today, we have enabled logs to remain on a Chromebox for meetings
  device after a crash
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:19+00:00'
  input_hash: 1991f596ce13d42faef33c3bff18fe7c8cf358c07ea96086b42313ef1d79dd4a
---

# What’s New with Chromebox for Meetings

With the Chrome OS 48 stable release, Chromebox for meetings administrators can instantly restart devices remotely from the Admin console. Devices retain system logs after a crash to make diagnosis easier, and Chrome 48 improves screen-sharing performance on low-bandwidth connections. The remote restart and logging features target administrators, while the screen-sharing improvement targets end users.

## Practical use

Useful for remotely maintaining meeting-room devices, diagnosing crashes, and improving screen sharing when network bandwidth is limited.

## Evidence and limitations

The source explicitly says logs remain after a crash and does not say that they remain after a reboot. Remote restart and logging require administrator use, and the screen-sharing improvement depends on the Chrome 48 update.

[Source](https://workspaceupdates.googleblog.com/2016/02/whats-new-with-chromebox-for-meetings.html)
