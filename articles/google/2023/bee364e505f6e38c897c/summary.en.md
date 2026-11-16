---
article_id: bee364e505f6e38c897c
source_content_hash: 6bd0c50197382acae427fd989ec8fda607f17bc65c21a77e059084527119c01f
source_summary_hash: ba926752b29b7e8ffecf00a648e7727aa0ca66d34f39aa49d3453adb2f38d87d
generated_at: '2026-11-16T12:44:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we’re giving admins the ability to delete individual spaces
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:41+00:00'
  input_hash: a26e0035a04431c1e18761fca555991d0481b44b37fdcd8c8419abd98909eed1
---

# Admin console space management adds deletion and member removal

The Google Chat space management tool in the Google Workspace Admin console adds two actions: deleting individual spaces and removing individual members from a space. The feature is available by default to super administrators; delegated administrators need the “Manage chat and space conversations” role to access it.

## Practical use

Useful for administrators who need to remove unused Chat spaces or manage an individual member’s access to a space.

## Evidence and limitations

This is an administrator feature and requires no end-user action. Delegated administrators must have the specified role. The blog says it is available to all Google Workspace customers through a staged rollout.

[Source](https://workspaceupdates.googleblog.com/2023/05/space-management-tool-update.html)
