---
article_id: 8bfff6e5611a7c8173b7
source_content_hash: a59509c1a201b792f44a48a601f5f272ed2129a7161dea72f4be904dfee6bedd
source_summary_hash: 3e96ed1c9388d85db1a81a41a8867da7988ccd945679439cca43879152ee0dca
generated_at: '2026-11-16T11:10:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it is actually independent of calendar sharing permissions and it is
  sourced by PeopleAPI
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:10:10+00:00'
  input_hash: c1343355284a2c956390d9ffeb34f6f05213dee9b34f46c9d3e1c81ea8ff7cd5
---

# View Supporting Calendar Delegates in Meeting Guest List

The blog announces that Google Calendar on the web now shows a new icon next to leaders who have a calendar delegate assisting with scheduling; hovering over the icon displays the person's information and allows initiating a chat directly. The icon appears in event details view, full-screen creation, and side-by-side scheduling view. It is independent of calendar sharing permissions and sourced via PeopleAPI relations "Assistant", "Admin Assistant", or "Exec Assistant", matching Google Contacts data; multiple assistants result in multiple icons.

## Practical use

Helps users quickly identify and contact the right scheduling support for a leader to streamline communication and event coordination; admins can refer to the documentation on maintaining these relationships via the Workspace Admin SDK API.

## Evidence and limitations

No admin control or end-user setting for this feature; icon data depends on PeopleAPI relationship data and will not appear if those relationships are not maintained; not based on calendar sharing permissions.

[Source](https://workspaceupdates.googleblog.com/2026/07/view-supporting-calendar-delegates-in-meeting-guest-list.html)
