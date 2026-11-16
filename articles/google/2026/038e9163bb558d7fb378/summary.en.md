---
article_id: 038e9163bb558d7fb378
source_content_hash: de18253c69910aff0b7a53206bcadf524d5191b121328c6ea4d89457fc6cee1e
source_summary_hash: 569b3e6374adbd1495811cd1b2e604f13e0494e742ba2e71acd0a2e5432b3eef
generated_at: '2026-11-16T11:31:50+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Administrators can now gain crucial context about the devices used
  to perform actions.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:51+00:00'
  input_hash: e6d31829193676732e178edb10a18e6fbff5da0df5f029a76a206a1ead520a86
---

# Workspace audit logs expand resource ownership, actor, and device fields

The blog describes three enhancements to Workspace audit logs: owner type and identity details within resource attributes, broader log-source coverage for resources and actor application information, and a new user device information attribute. Device fields include device ID, operating system version, and device type, providing investigation context in investigation tools, the Admin SDK Reports API, SecOps, and BigQuery; rollout was scheduled to begin on April 29, 2026, with up to 15 days for visibility.

## Practical use

Useful for planning resource ownership checks, tracing action origins, and analyzing device context during security investigations, as well as identifying new fields to incorporate into existing log analysis workflows.

## Evidence and limitations

Availability was limited to Workspace editions with eligible audit log licenses. Supported data sources differ by attribute, so not every log can be assumed to contain every field. The article provides no measured detection accuracy or investigation efficiency results.

[Source](https://workspaceupdates.googleblog.com/2026/04/workspace-audit-logs-new-functionality-and-expanded-event-fields-in-the-admin-console.html)
