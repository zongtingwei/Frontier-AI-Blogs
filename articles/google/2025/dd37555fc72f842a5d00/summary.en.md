---
article_id: dd37555fc72f842a5d00
source_content_hash: 74179f789ba52d0056acaaba3d7dc026f3484f90ec20881cd2ba89576b358276
source_summary_hash: e2e7870496b517bed65920fbfaa25554e88331ce537239c8748be63dd8d84a44
generated_at: '2026-11-16T11:35:08+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Existing space managers will now be owners. Owners will retain full
  control over the space.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:10+00:00'
  input_hash: 8de57c254aadcbd4f9b09e5fcee48f8f1041444bd4e01b73e15ac45cb3493004
---

# Google Chat spaces add an owner role and more granular management permissions

The blog described three Google Chat space roles: owners, managers, and members. Existing space managers would become owners with full control, new managers would have most of the same permissions but could not delete spaces or promote users to owners, and the member role would remain unchanged. Owners and managers could configure role-based permissions for actions such as using @all, adding apps, and toggling history; the feature was enabled by default for all spaces without an administrator switch and rolled out by release domain.

## Practical use

Supports delegation of routine space administration while reserving space deletion and owner promotion for owners.

## Evidence and limitations

Eligibility at the time included all Workspace customers, Workspace Individual subscribers, and personal accounts. Gradual rollouts were scheduled from September 29, 2025, for Rapid Release domains and October 16 for Scheduled Release domains, each taking up to 15 days. The post listed only selected permission examples rather than a complete permission matrix.

[Source](https://workspaceupdates.googleblog.com/2025/09/new-role-chat-spaces-owner-manager.html)
