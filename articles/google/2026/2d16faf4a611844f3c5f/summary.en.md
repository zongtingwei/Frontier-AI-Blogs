---
article_id: 2d16faf4a611844f3c5f
source_content_hash: 4c7b2e8c5521b98b4f2bd7ae6482b9d6ea6bdc09dd19d71287bad2e735402680
source_summary_hash: 9b1c4db2fb9256a76d445f225f7f6a159f0816a16b85dd1dd6c5c8af7728a7fa
generated_at: '2026-11-16T11:33:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: With this update, all items with legacy restricted access will be automatically
  migrated
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:26+00:00'
  input_hash: faad49f29eca8350eed0cefef739a6fce169b4b591e12fedcd35b614efcc12a8
---

# Google Drive migrates legacy restricted-access items to limited access

The blog described an automatic migration of Google Drive files and folders with legacy restricted access to the limited access setting, without changing who could see or access them. After migration, owners could audit their affected files using owner:me is:limitedaccess, and automatically migrated items would identify Google Drive as having applied the setting. At the time of the announcement, the change was available for personal accounts, with gradual rollouts for Rapid Release and Scheduled Release domains planned to begin on April 9 and April 16, 2026, respectively.

## Practical use

Provides a post-migration audit method for owners to identify limited-access items and check who applied the setting.

## Evidence and limitations

Neither administrators nor end users had a migration control. The announcement covered all Workspace customers, Workspace Individual subscribers, and personal accounts, with up to 15 days for feature visibility in domains; it does not establish the migration status of any particular account.

[Source](https://workspaceupdates.googleblog.com/2026/04/migration-update-on-restricted-access-items.html)
