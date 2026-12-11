---
article_id: d95b5462db02188727f5
source_content_hash: 5c349fdf4d3aa52bc4ad2f8413b354deb5411fe334fc1303b8da54c3bb2aea5b
source_summary_hash: 385b017288cdd7873c9fbe9e91f4caf4ee55ddc692c99728f918caa35a72be56
generated_at: '2026-12-11T03:01:02+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: You can also approve or deny a request, and choose whether a denial
  also blocks the connector.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:02+00:00'
  input_hash: 48409b2ff9d0282f6e9ee4972d5bf1f92a667c9f3418b2b6459a0aa2e4c56fcd
---

# Manage Connector Requests Through the Admin API

The post introduced Admin API support for listing an organization's connectors and connector requests, including each requester, and for approving or denying requests with an option to block a connector upon denial. Reads accept the read:connectors, read:org_audit, or read:compliance_org_data scope, while writes require write:connector_requests. Administrators can also set and remove blocks, with every API change recorded in the compliance activity feed.

## Practical use

This enables organizations to automate connector request reviews, blocking policies, and compliance recordkeeping.

## Evidence and limitations

The connector endpoints were in beta on Enterprise plans at the time, and HIPAA organizations were not included.

[Source](https://claude.com/changelog/admins-can-now-audit-connectors)
