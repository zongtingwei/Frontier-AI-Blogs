---
article_id: f3254a3de88149ed64a6
source_content_hash: 5c892c5f9d530a17ffbd7850524c2c86d2b699686699e24ff91e27b1c913afb8
source_summary_hash: 1f2cabeaa8c0a1cc4caf8fd1764796c6ed36854fe966313b493e41180690c27e
generated_at: '2026-11-16T11:35:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins or end users can reassign users in custom roles in impacted
  groups to the default role
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:52+00:00'
  input_hash: a33c26c7e54950ea57e056859e823145fd3b9a85d97c7887e186950ee23b3a84
---

# Google Groups Changes Custom Role Support for Managing and Viewing Members

The blog announced that starting September 15, 2025, Google Groups would no longer allow new custom roles for “Who can manage members” and “Who can view members,” or allow member management to be set to the entire organization. Starting January 5, 2026, existing custom roles for those permissions would stop applying, and entire-organization member management settings would change to all group members; affected users would need to use default roles such as owner, manager, or member according to their responsibilities.

## Practical use

Serves as a group permission migration checklist for reviewing custom roles and organization-wide management settings, including whether affected users should become managers.

## Evidence and limitations

The change concerned these two membership permissions and did not mean that all custom roles were being removed. Member viewing could still be set to the entire organization, while the post recommended restricting it to group members where privacy was needed. The dates reflected the plan announced at the time.

[Source](https://workspaceupdates.googleblog.com/2025/06/upcoming-changes-for-who-can-manage-and-who-can-view-custom-roles-in-google-groups.html)
