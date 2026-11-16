---
article_id: fe014d714424f0f5ab33
source_content_hash: 33132dd952103a03e9b8e182f17e4ca2c8af55285ad9c09894e86b62f75acaa6
source_summary_hash: 86aca98403b3e9a197864b85d99e815bc281e16d07bb0aa029ded1cb45bf0f9b
generated_at: '2026-11-16T11:34:07+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Additionally, we have also added filtering support for the Actor application
  info attribute for Gmail log events.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:09+00:00'
  input_hash: 002bb4068806fa68918183857724c43cf92638a17dec2f7564947305266b0500
---

# Workspace audit logs expand filtering and event fields

The blog described four Workspace audit-log enhancements: more granular Gmail and Drive resource filtering in the security investigation tool, including classification labels, plus Gmail actor application information filtering; applicable events sent to SecOps also gained application and network fields. AdminSDK Activities.List added RegionCode and OAuthClientId filtering through networkInfoFilter and applicationInfoFilter, respectively, while events published to AdminSDK and BigQuery gained OwnerDetails to identify resource owner types and identities.

## Practical use

Administrators can narrow investigations by sensitive-content labels, region, or application, and use ownership information to trace resources and refine log queries and analysis workflows.

## Evidence and limitations

Availability was limited to Workspace licenses eligible for audit logs, with classification labels available only in some editions; there was no end-user setting, and both release tracks had a gradual rollout of up to 15 days. The specific new SecOps fields appeared only in an image, so the supplied text does not establish the complete list; SHARED_DRIVE appeared in the Owner Type list without further explanation.

[Source](https://workspaceupdates.googleblog.com/2026/03/workspace-audit-logs-new-functionality.html)
