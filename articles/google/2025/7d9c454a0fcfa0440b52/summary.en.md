---
article_id: 7d9c454a0fcfa0440b52
source_content_hash: 917de307f5a8d4f0824feb1eedac5f2990f06b79e27ac4c3bbef507b41b83b29
source_summary_hash: c216305781a742b594b9af41ec1cf38f1979e974c3a32784436a44e883880f2e
generated_at: '2026-11-16T11:38:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: can now see the members of the shared calendar, i.e. who their events
  are shared with.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:16+00:00'
  input_hash: 776318b57d76fd1e2ff7eb95be3f41da607abbb532daa42e02301b315f47d61d
---

# Google shared calendars let event editors see sharing members

The blog explained that users with “Make changes to events” permission could previously create events on shared calendars without knowing who those events were shared with; the update let them view calendar members to identify the audience. For users with writer permission, the Calendar API methods Acl.list and Acl.get could also return members, while Acl.watch could notify them of membership changes. Gradual rollout to Rapid and Scheduled Release domains was scheduled to start February 4, 2025, with visibility within 15 days.

## Practical use

Event editors can check the sharing audience when entering content, and developers can use the API to display members and track membership changes.

## Evidence and limitations

Viewing members does not grant permission to manage sharing: changing other users’ access still requires “Make changes and manage sharing” permission; the announcement covered all Workspace customers, Individual subscribers, and personal Google accounts.

[Source](https://workspaceupdates.googleblog.com/2025/02/know-who-event-is-shared-with-when-using-shared-google-calendars.html)
