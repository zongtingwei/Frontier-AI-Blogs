---
article_id: ab48c53026ea1f5041f0
source_content_hash: e410035a69ad0c8664309899112d614915569ae61b13d3c84316e52da4cf6e73
source_summary_hash: 7196b25c12c6eb27f6dfdbcffe4fd8eb7b361f2cc60dfb5a92da3756a7f37257
generated_at: '2026-11-16T12:53:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When you delete a user, you can choose to transfer their future events
  to a new owner
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:35+00:00'
  input_hash: 9397114a02673331f26f2a9b8ae567f36734eab2304cf510b2c49207b091ded0
---

# Admin Tools for Managing Former Employees’ Google Calendar Events

The blog introduces Admin console tools for calendar events belonging to former employees. When deleting a user, an admin can transfer future events to a new owner and optionally release the resources they occupy. If events are not transferred, admins can opt to have Calendar automatically cancel the deleted employee’s future events 21 days after deletion. At other times, including after suspension, admins can manually transfer or cancel events and release resources through Manage User Data, with ownership transfer also available through the Data Transfer API.

## Practical use

Admins can incorporate calendar cleanup into employee-exit workflows, preventing unmanaged future meetings and stale reservations of rooms or other resources.

## Evidence and limitations

The service is available only to Super Admins and admins with the Data Transfer privilege. The 21-day cancellation rule and rollout status are historical details, and the blog does not discuss exceptions or recovery procedures.

[Source](https://workspaceupdates.googleblog.com/2017/09/admin-console-tools-to-better-manage.html)
