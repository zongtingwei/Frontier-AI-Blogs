---
article_id: bdb0ca4ac21c22893133
source_content_hash: ff5624cc1e9ae0d26b93b8b861b04250f358c4598dc9e346470077a814135e3b
source_summary_hash: 64b6871309fd7b373c067f2d814c59d22ca5ab162cc8395d5fb17dccec147568
generated_at: '2026-11-16T12:41:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: gives admins the ability to enable or disable user access to AppSheet
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:30+00:00'
  input_hash: 3b2942779aeab96f2745587176609a711be6cd09348eb2161b8d9815fcd351e4
---

# New Admin Console Setting to Control Access to AppSheet

The blog announced that starting December 14, 2020, Google Workspace admins would see a new AppSheet control in the Additional Google services section of the Admin console, enabling or disabling user access at the domain, organizational unit (OU), group, or user level. The default for the new control depended on the setting for managing access to services that aren't controlled individually, combined with factors such as whether the organization pays for an AppSheet subscription; for example, it would be ON for everyone if an AppSheet subscription existed. Turning the service off would disable access for all app creators and users and stop applications from running, and admins could use the Token Audit Log to find who in the organization uses AppSheet.

## Practical use

Admins can use this to understand the various default configurations, the conditions for receiving impact notification emails (by January 5, 2021), the effects of disabling the service, and how to filter the Token Audit Log (Reports > Audit Log > Token) by Application name "AppSheet" to identify users.

## Evidence and limitations

The blog describes rollout progress from December 2020 to February 2021 (paused January 12, 2021, resumed February 8, and completed as of February 25, 2021), not the product's current state; availability is limited to the listed Google Workspace and G Suite editions.

[Source](https://workspaceupdates.googleblog.com/2020/11/admin-control-appsheet.html)
