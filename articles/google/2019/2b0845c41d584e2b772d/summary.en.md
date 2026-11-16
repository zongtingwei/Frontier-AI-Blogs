---
article_id: 2b0845c41d584e2b772d
source_content_hash: 89f53608a3fed4176ec138edeefe7b8170a1531cc1420e172ad6ba3651b4737d
source_summary_hash: e98b669dd459d7970691a8c624da20acbbd3e6cff5bb05880a78bb390c3d47e3
generated_at: '2026-11-16T12:52:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Consolidated Google Groups audit logs are now available in the
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:52:49+00:00'
  input_hash: 704ab2a408d6bc8df0cbde1ec5b602fa90f9db9f73d8830f50273e25569d5fb1
---

# Consolidated Google Groups Audit Logs in G Suite and GCP

The blog announced two changes: a new consolidated groups_enterprise log in the G Suite Admin SDK Reports API covering group and membership changes across all products and APIs (previously split across the groups and admin logs), and the addition of Google Groups information to Cloud Audit Logs in Stackdriver, an opt-in feature that does not change log visibility in the G Suite Admin console.

## Practical use

Admins can use the unified groups_enterprise log to streamline group administration and access monitoring; GCP customers can see group information in Cloud Audit Logs to strengthen security and audit transparency when granting access to GCP resources via IAM policies.

## Evidence and limitations

GCP Cloud Audit Logging is OFF by default and must be enabled under Legal & Compliance sharing options in the admin console; the groups_enterprise log was available via API at the time, with Admin console availability planned for the future.

[Source](https://workspaceupdates.googleblog.com/2019/05/google-groups-audit-logs-adminsdk-gcp-api.html)
