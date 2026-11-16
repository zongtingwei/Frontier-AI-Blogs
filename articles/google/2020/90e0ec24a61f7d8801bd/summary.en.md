---
article_id: 90e0ec24a61f7d8801bd
source_content_hash: 7f794db8f2e7a9137fa7ad890a73cdb00fe57be36a59edc558a28c577be4f248
source_summary_hash: 4900a8c8d9604f38ffd39e4660ce615baa323b75766bda3d5b9082d3a0d47e1d
generated_at: '2026-11-16T12:41:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: audit logging is a critical component in effectively managing secure
  chat usage
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:25+00:00'
  input_hash: 9e24bfb33210966b09866aa6176df90c811cf1a500f9393755494ecb778e4d45
---

# New Events in Google Chat Audit Logs

The blog announced new audit-logged user events in Google Chat, including invites sent, messages edited, attachments uploaded and downloaded, and room members added or removed. Each log was also expanded with additional fields such as message ID, room ID and name, attachment name and hash, external room, room history setting, recipient, and attachment URL. These additional fields are available only via the Reports API or the security investigation tool.

## Practical use

Lets admins audit chat usage within their domain and notes that the feature is on by default in the Admin console, with additional fields requiring the API or security investigation tool.

## Evidence and limitations

A launch note; gradual rollout started October 27, 2020, and the feature is not available to Workspace Essentials and Enterprise Essentials customers, with clear restrictions on accessing the additional fields.

[Source](https://workspaceupdates.googleblog.com/2020/10/new-events-in-google-chat-audit-logs.html)
