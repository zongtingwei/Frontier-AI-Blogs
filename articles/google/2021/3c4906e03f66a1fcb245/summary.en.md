---
article_id: 3c4906e03f66a1fcb245
source_content_hash: 352ced0faf6efe870e7f59fe99b980bec593cb0febddf7dc88c42a049b949574
source_summary_hash: 004964bbcde5c721c44fde5f118a033d4a39ecae018c1185ab6ba660b791cac8
generated_at: '2026-11-16T11:52:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: restricts data and content sharing between Google Workspace accounts
  and personal Google accounts in Gmail, Drive, Docs, Sheets, and Slides on iOS
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:16+00:00'
  input_hash: fb39fbaf7e2b18ab9bbfa4275be5834042fa19053ae44a3aa4a4034ee00536a6
---

# New iOS Data Protection setting restricts data sharing between Google Workspace and personal Google accounts

The blog introduces a new admin setting for iOS that restricts data and content sharing between Google Workspace accounts and personal Google accounts in Gmail, Drive, Docs, Sheets, and Slides. When enabled, users can only share or save files, emails, and copied or pasted content within Workspace accounts, preventing accidental saves to personal Google Drive. The setting is off by default and can be enabled at the OU or domain level.

## Practical use

Helps enterprise admins reduce corporate data exfiltration risk on iOS, complementing previously released copy-paste and drag-and-drop restrictions.

## Evidence and limitations

Only available to Google Workspace Enterprise Standard, Enterprise Plus, and Education Plus customers; off by default and requires admin enablement; content is a snapshot of the feature launch.

[Source](https://workspaceupdates.googleblog.com/2021/05/additional-ios-data-protection-settings.html)
