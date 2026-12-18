# Stream Google Workspace audit log events directly to Google Cloud Logging

Source: https://workspaceupdates.googleblog.com/2026/12/stream-google-workspace-audit-log-events-directly-to-Google-Cloud-Logging.html

To help security and IT teams centralize observability and streamline threat investigations, Google Workspace administrators can now stream Google Workspace audit log events in near real time directly to a Google Cloud project in Google Cloud Logging. By exporting logs from selected Google Workspace applications—such as Gmail, Google Drive, and Google Chat—to Cloud Logging, organizations gain flexible, scalable control over how they analyze, retain, and route Workspace activity data.

Once enabled, streaming Workspace audit logs to Google Cloud Logging lets admins:

- **Unify security investigations:** Query and correlate Google Workspace activity logs alongside Google Cloud audit logs in Logs Explorer.
- **Manage volume and costs:** Filter or exclude log events before ingestion using Cloud Logging sinks.
- **Meet custom compliance needs:** Configure custom retention periods, storage regions, and customer-managed encryption keys (CMEK) in Cloud Logging buckets.
- **Integrate with third-party SIEMs:** Route log events in near real time to third-party SIEM platforms or other destinations using Cloud Logging sinks and Pub/Sub.

**Important considerations:**

- Only log events created after you turn ON the export are streamed to Cloud Logging; historical log events are not backfilled.
- By default, Cloud Logging retains exported log events for 30 days (which can be customized in Cloud Logging buckets), and ingestion and storage costs are billed to the destination Google Cloud project.
- This project-level export streams logs for selected Google Workspace applications to a specific Google Cloud project, and is distinct from organization-level sharing of admin, user, OAuth, SAML, and Access Transparency logs via Share data with Google Cloud services.

### Getting started

- **Admins:** This feature will be **OFF by default** and can be enabled at the domain level by a super administrator via *Admin console > Reporting > Data integrations > Cloud Logging export* (requires a Google Cloud project in your organization with billing turned on). Visit the Help Center to [learn more about exporting log events to Google Cloud Logging](https://knowledge.workspace.google.com/admin/reports/export-log-events-to-google-cloud-logging).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now

### Availability

- **Enterprise:** Enterprise Standard and Plus
- **Education:** Education Standard and Plus
- **Other Editions:** Frontline Plus; Enterprise Essentials Plus

### Resources

- Google Workspace Admin Help: [Export log events to Google Cloud Logging](https://knowledge.workspace.google.com/admin/reports/export-log-events-to-google-cloud-logging)
- Google Workspace Admin Help: [Share data with Google Cloud services](https://knowledge.workspace.google.com/admin/getting-started/share-data-with-google-cloud-services)
- Google Cloud: [Cloud Logging pricing](https://cloud.google.com/stackdriver/pricing)
