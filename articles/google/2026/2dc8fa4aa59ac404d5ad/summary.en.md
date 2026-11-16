---
article_id: 2dc8fa4aa59ac404d5ad
source_content_hash: c026ce52ea59db98eb7ab942dff371df9524760e40e1f698996c3cb336a48c88
source_summary_hash: 6fa9782b3aff8fb16165653cc0b2b2a8090a366cb6ad07a01bababacf3c075a7
generated_at: '2026-11-16T11:34:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This update allows group owners and managers to grant specific roles
  the ability to edit a group's
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:35+00:00'
  input_hash: 3d9fc0dd358037df59a8aa19a2cec70087f92357c07b23776fd6efbc8e5a9884
---

# Google Groups adds a separate permission for editing group names and descriptions

The blog introduced a standalone “Who can modify group details” permission in Google Groups, allowing owners and managers to limit name and description editing to owners, managers, or all members, with owners and managers remaining the default. Previously, allowing an ordinary member to edit these details required granting manager status with broader permissions; the new setting enabled separate authorization. All members would also be able to view the group settings page, while editing would still depend on roles and permissions; the two release tracks were scheduled to begin on February 19 and March 5, 2026, respectively.

## Practical use

Allows group name and description maintenance to be delegated to members without granting broader manager permissions solely for that task.

## Evidence and limitations

The announcement covered all Workspace customers and personal accounts, with no administrator control. Visibility of the settings page did not imply editing rights; feature visibility was expected within 1–5 days for Rapid Release domains and 1–3 days for Scheduled Release domains.

[Source](https://workspaceupdates.googleblog.com/2026/02/manage-permission-to-edit-group-details.html)
