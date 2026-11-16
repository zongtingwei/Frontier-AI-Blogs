---
article_id: 02aa53f753a5985c08c7
source_content_hash: 4199bd14e1ff6aa63b6f82e26bc5ada8693bea49270fc515897d6ce33cc5b9b8
source_summary_hash: 432d28a424d89b12c54620ff3f43b159ec616627e63e11712a5300ac2ee38973
generated_at: '2026-11-16T11:46:43+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins can now turn the following actions on or off for Google Workspace
  data
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:43+00:00'
  input_hash: e25c2c24f724d8dae4029a45f3ec7849ce6827a09641e861206595ec1db5de1b
---

# More Workspace Data Exfiltration Controls for iOS Devices

Google expanded iOS data exfiltration protections for Google Workspace. Administrators can control copying Workspace data to personal apps, sharing it to personal accounts through AirDrop or the iOS share sheet, AirPrint, saving items to files, saving images or videos to iOS Photos, and assigning items to Contacts. Policies can be applied at organizational-unit level through the Admin console’s iOS data-sharing settings.

## Practical use

Useful for organizations that need to restrict sensitive data from moving from managed Workspace apps to personal apps, device storage, or external accounts.

## Evidence and limitations

The blog describes administrator policies and restricted actions but provides no measured blocking effectiveness or security-incident data. End users have no independent setting; most restricted actions are hidden, while Save to files displays a notice. Availability was limited to specified Enterprise and Cloud Identity Premium customers.

[Source](https://workspaceupdates.googleblog.com/2022/12/more-workspace-data-protection-ios-devices.html)
