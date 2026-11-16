---
article_id: 2faa049c4f6f59cded56
source_content_hash: f4ea1da2411220ebc5b943958cbefa07c251d7a110895ab7062e6b974c1dadc5
source_summary_hash: dd572370fa75333f3ea0461bf17b72461d4767f1546c7fc94cc97cb7e4f1cf1e
generated_at: '2026-11-16T13:13:12+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’ve added a new event to the OAuth Token Audit Activity Events
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:14+00:00'
  input_hash: f2505e25407c82b165a0ed158a84d54767f13735d4514a5c8ba9e58a33d37200
---

# New G Suite OAuth API Activity Reporting

The blog announces a new “Activity” event in OAuth Token Audit Activity Events in the Reports API and Admin console. It shows how second- and third-party apps use granted G Suite OAuth API tokens, while a new Scope_data parameter in Authorize and Revoke events enables filtering by granted OAuth scope and product bucket. The event is triggered when an application calls a Google Product API on a user’s behalf, and organizations with many apps may see a large increase in log traffic.

## Practical use

Administrators can retrieve activity through Activities.list() with applicationName=token or through Admin console Reports > Audit > Token, then identify called API methods and filter exposure by authorization scope.

## Evidence and limitations

The feature was limited to specified G Suite Enterprise, Enterprise for Education, Drive Enterprise, and Cloud Identity Premium editions. The blog warns that organizations with many apps may see substantially more events but provides no false-positive rate, audit-effectiveness measure, or risk-reduction data.

[Source](https://workspaceupdates.googleblog.com/2019/06/new-g-suite-oauth-api-activity-reporting.html)
