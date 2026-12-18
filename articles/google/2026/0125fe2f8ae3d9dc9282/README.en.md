# Direct Google Workspace Audit Log Streaming to Cloud Logging

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-17

The post describes near-real-time streaming of audit events from selected Workspace applications, including Gmail, Drive, and Chat, into a specified Google Cloud project. Administrators could correlate logs in Logs Explorer, filter events with sinks, route them through Pub/Sub to third-party SIEMs, and configure retention, storage regions, and CMEK; the project-level export was off by default and required a super administrator to enable it under Data integrations with billing active on the destination project.

## Practical use

It helps security and IT teams centralize Workspace and Google Cloud investigations, manage ingestion and costs, and support custom retention and external threat-investigation workflows.

## Evidence and limitations

Only events created after enablement are streamed, with no historical backfill. Retention defaults to 30 days and ingestion and storage are billed to the destination project. Availability covered Enterprise Standard and Plus, Education Standard and Plus, Frontline Plus, and Enterprise Essentials Plus, and this export was distinct from organization-level log sharing.

[Source](https://workspaceupdates.googleblog.com/2026/12/stream-google-workspace-audit-log-events-directly-to-Google-Cloud-Logging.html)
