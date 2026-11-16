---
article_id: 500ee9a7b1cd1ced3016
source_content_hash: 2ba53354677c72d2e617e98d66b1b61e9e87149afa94151dff782cfefcd05a84
source_summary_hash: d33bae540a9c082b3f2b8b3a0817e8ee626a4d5db39187dfb11921153c1f9626
generated_at: '2026-11-16T12:39:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins will now be able to see events that include both their organization
  and another external organization or user
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:39:25+00:00'
  input_hash: 1018b6fc5f44bfc2986a9c1e84f19eccd915010339a7d31e2d9e480cc4dba6cf
---

# See Google Drive Events Involving External Users in Audit Logs

The blog says administrators can now see Drive audit-log events involving both their organization and an external organization or user, including copy, move, and access-control changes. For example, if an external guest copies an organizational document into their own organization, that copy event appears in the organization’s audit logs, adding visibility into potential exfiltration activity.

## Practical use

Useful for security and compliance teams investigating file operations created by external collaboration and possible copying or data-exfiltration behavior.

## Evidence and limitations

The feature requires a Google Workspace environment with Drive audit logs. The article does not specify retention periods, event delays, detection accuracy, or the complete scope of visible events. End users have no new action.

[Source](https://workspaceupdates.googleblog.com/2022/03/see-google-drive-events-involving.html)
