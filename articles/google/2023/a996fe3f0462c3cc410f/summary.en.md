---
article_id: a996fe3f0462c3cc410f
source_content_hash: 2cf02ab88e755b5caa098766b8dd7dca2a0204fcec6347841e1dc5a6623c523b
source_summary_hash: 28f95ced39b786373e573749b3efddc7522c10c01d8d7b076b356dd9c5c93174
generated_at: '2026-11-16T11:44:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Directory Sync is an alternative to Google Cloud Directory Sync (GCDS)
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:25+00:00'
  input_hash: 82c58ef27ce96cb093bd8a7b51423dd4746613bb71e68fbf6688a765b1ab4045
---

# Sync Azure Active Directory Users and Groups with Directory Sync

Google Workspace administrators can use Directory Sync to synchronize users and groups from Azure Active Directory into the Google Cloud Directory, as an alternative to Google Cloud Directory Sync without managing on-premises hardware and deployments. The feature was in open beta with no sign-up required; each administrator could add up to one Azure Directory connection, and Microsoft Azure Active Directory required Global Administrator privileges.

## Practical use

This can help organizations synchronize identity and group data from Azure into Workspace while reducing maintenance of local synchronization infrastructure. Administrators can also delegate management through the new Directory Sync administrator role.

## Evidence and limitations

The blog describes an open beta and says organizations should review its features to determine suitability. Each administrator can add at most one Azure Directory connection, and Azure requires Global Administrator privileges; full rollout to Rapid Release and Scheduled Release domains was expected to take 1–3 days. There was no end-user impact.

[Source](https://workspaceupdates.googleblog.com/2023/07/sync-azure-active-directory-users-groups-using-directory-sync.html)
