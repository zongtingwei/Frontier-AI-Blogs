---
article_id: a96e604ab54024ae47fa
source_content_hash: 49037c5f6a3b4adcf9eba5fcdda9f64dea57a8fb131a66d951e28946f8f1274f
source_summary_hash: d2dc1d30d5b0231b70ce6b3d53153af3b90e55253cae2e9b4a140623a3c6cc71
generated_at: '2026-11-16T11:47:00+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Today, we’re announcing the ability to personalize multi-send emails
  with mail merge tags like @firstname and @lastname
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:00+00:00'
  input_hash: d49103d91651b9eab592aa27163ea0b716540a509a7b992ee0151645b6456e31
---

# Gmail Multi-Send Emails Support Built-In Merge Tags

The blog introduced mail merge tags for Gmail multi-send mode, including @firstname, @lastname, @fullname, and @email. Names are taken from Google Contacts when available; for recipients who are not in Contacts, Gmail tries to infer first and last names from the formatting, and a preview sent to the sender uses the values for the first recipient.

## Practical use

This supports personalized event notices and customer newsletters while retaining separate reply threads for large recipient groups.

## Evidence and limitations

At the time, multi-send mode had to be enabled first and only the four listed built-in tags were supported. Spreadsheet-based custom tags were described as a future release. Name inference may be inaccurate, so the blog recommended adding recipients to Google Contacts. Personal Google Accounts and the listed excluded editions were unsupported.

[Source](https://workspaceupdates.googleblog.com/2022/10/gmail-built-in-mail-merge-tags.html)
