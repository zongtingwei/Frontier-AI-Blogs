---
article_id: 132bc410a4f9f25818a6
source_content_hash: 516d7d0dc71bac61f5f0135d19bf0061e57eba1c69b490851a07082a54b99bcf
source_summary_hash: e36a8cb36e4a67fc037a422f216e1e28d7f7e7e0694e89ae7a2c3110ae6416ee
generated_at: '2026-11-16T11:09:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: review usage and audit data access in the security investigation tool
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:11+00:00'
  input_hash: 1e358fd164d1882f9d7eb27dad677239a010f4c1b3c0a22582fa060601a3576d
---

# Comprehensive Audit Logs for Gemini Notebook in the Workspace Admin Console

Google Workspace administrators can now access comprehensive audit logs for Gemini Notebook in the Admin console, covering a wide range of user actions including notebook visibility, user identity, IP address, and resource context. Logs can be reviewed in the security investigation tool and audit and investigation tool, or exported to BigQuery (disabled by default until turned on). The blog notes that while audit log storage follows standard Workspace regional routing policies, Gemini Notebook user data—notebooks, sources, and chat histories—is stored globally and does not currently support data regionalization. Rollout began September 3, 2026, for customers with access to the relevant investigation tools.

## Practical use

Helps administrators audit Gemini Notebook usage and data access across their organizations for regulatory compliance, understanding collaboration patterns, and protecting company data.

## Evidence and limitations

Only available to Workspace customers with access to the security investigation tool and audit and investigation tool; BigQuery export is disabled by default; Gemini Notebook user data does not support data regionalization.

[Source](https://workspaceupdates.googleblog.com/2026/08/introducing-comprehensive-audit-logs-for-Gemini-Notebook-in-the-Workspace-Admin-console.html)
