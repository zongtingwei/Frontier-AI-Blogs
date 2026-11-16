---
article_id: 8bf40c9882c3d3910c29
source_content_hash: 70337a011f774633e95c28111b873cf29f54502b7fe6793450400333977f08ef
source_summary_hash: 36599cce8d800b0d219601e13054b88779643a119c435fe3155d1984c85b99ce
generated_at: '2026-11-16T12:41:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: audit logs in Google Drive for activity triggered by Gemini for Google
  Workspace
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:53+00:00'
  input_hash: 019cd275f65cc2a9a295cf52077d5671622e0f7f65bee3772bc5d2617a1f5fb2
---

# Adding audit logs for Gemini for Google Workspace activity

The blog announces that admins can now see new audit logs in Google Drive for activity triggered by Gemini for Google Workspace. For example, when Gemini accesses data from a set of files in response to a user query, an 'item content accessed' event is generated for each accessed file in the Drive log events. The feature is on by default, with relevant events appearing in logs automatically and no admin action required.

## Practical use

Administrators gain transparency into how Gemini for Google Workspace and Gemini apps leverage Drive content, providing granular visibility for security and compliance.

## Evidence and limitations

The logs focus on instances where Gemini accesses Drive files on behalf of users; the ability to run a search depends on the Google Workspace edition, administrative privileges, and the data source, though searches can be run on all users regardless of their edition.

[Source](https://workspaceupdates.googleblog.com/2024/06/adding-audit-logs-for-gemini-for-google-workspace-activity.html)
