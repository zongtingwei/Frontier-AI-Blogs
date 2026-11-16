---
article_id: cc8649b58329bb2d77b4
source_content_hash: f4c2ac51ae9db1e70fc0676928b4e3a52bcd6dec1c8d99b4f0d4445f50b0554d
source_summary_hash: 5125c478ea119344cc1473e45af89765f61d9dc27bceef9f6c6ec48111e43d45
generated_at: '2026-11-16T11:35:42+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This allows admins to track user activity and interactions with Gemini
  in the Gemini app and Workspace apps
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:44+00:00'
  input_hash: 9869bde4c5a8d03721da1a89f2419fcc88065f3758b526e56420f8c9bb07ff99
---

# Gemini audit logs become accessible through the Reports API and investigation tools

The blog introduces administrator access to Gemini audit logs through the Admin SDK Reports API, tracking user activity in the Gemini app and Workspace, including actions, applications, and features used. Logs can support counts of active users, feature-use frequency, and last-used timestamps to help identify training needs and frequent users; the information was also scheduled for the audit and security investigation tools to support activity reviews and investigation of potential security and privacy issues.

## Practical use

Useful for planning organization-wide Gemini usage reporting, allocating training resources, and incorporating logs into existing administrative analytics and audit workflows.

## Evidence and limitations

Usage logs do not demonstrate productivity gains. The API was available at the time, while the investigation tools began an extended rollout on July 1, 2025. Gemini logs require relevant product eligibility, and the security investigation tool has additional edition restrictions; not all tools are available to every customer.

[Source](https://workspaceupdates.googleblog.com/2025/07/gemini-audit-logs-reporting-api-audit-and-security-invesitgation-tools.html)
