---
article_id: 0125fe2f8ae3d9dc9282
source_content_hash: 03f153f49162a1cce8c41b437317e3f9fd6a7c4f52a13c6c699bd5e85e1a0bb4
source_summary_hash: 8831ecc8b5085060d5a2b14a08f2c1723c459f0c52c2bbddcf4684e3b53e4ef3
generated_at: '2026-12-18T01:54:23+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Only log events created after you turn ON the export
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-18T01:54:23+00:00'
  input_hash: 55c95e0fa9533c46b4fac6c2ef580a9825e3ce0cc4aa5c9cdcdfaebca96824f8
---

# Direct Google Workspace Audit Log Streaming to Cloud Logging

The post describes near-real-time streaming of audit events from selected Workspace applications, including Gmail, Drive, and Chat, into a specified Google Cloud project. Administrators could correlate logs in Logs Explorer, filter events with sinks, route them through Pub/Sub to third-party SIEMs, and configure retention, storage regions, and CMEK; the project-level export was off by default and required a super administrator to enable it under Data integrations with billing active on the destination project.

## Practical use

It helps security and IT teams centralize Workspace and Google Cloud investigations, manage ingestion and costs, and support custom retention and external threat-investigation workflows.

## Evidence and limitations

Only events created after enablement are streamed, with no historical backfill. Retention defaults to 30 days and ingestion and storage are billed to the destination project. Availability covered Enterprise Standard and Plus, Education Standard and Plus, Frontline Plus, and Enterprise Essentials Plus, and this export was distinct from organization-level log sharing.

[Source](https://workspaceupdates.googleblog.com/2026/12/stream-google-workspace-audit-log-events-directly-to-Google-Cloud-Logging.html)
