---
article_id: 814626f69937d6dd8b3f
source_content_hash: 82c56b04351591b479803d6370d1a7af0c83c0f93ad95ca64c740743daf827ef
source_summary_hash: 37e4cb78179b206189e2c86d6e672d8d8b285f42251e169e6ee79624438fbfef
generated_at: '2026-11-16T11:35:20+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: you can now access log events for the new data migration service in
  the audit and investigation tool
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:26+00:00'
  input_hash: 14c288cacf68fdd1b3cc11df0a866d2b25295254cbaae84540f2ab7adc7eac2e
---

# Data Migration Log Events Added to the Admin Console

The blog announced that log events for the new data migration service could be accessed through the audit and investigation tool and the security investigation tool, allowing administrators to search for migration initiators, data types, setup or execution times, and migration progress. Customers with access to the security investigation tool could also inspect migrated objects, troubleshoot issues, and create custom rules; selected editions supported BigQuery exports, whose gradual rollout began on June 17, 2025, with up to 15 days for visibility.

## Practical use

Administrators can use these logs to track migration responsibility and progress, locate issues, and, where eligible, conduct further analysis and create custom reports in BigQuery.

## Evidence and limitations

The audit and investigation tool was available to all Workspace customers, while the security investigation tool and BigQuery exports were limited to specified editions with different eligibility lists. Cloud Identity Premium was listed for the security investigation tool but not for exports. End users required no action.

[Source](https://workspaceupdates.googleblog.com/2025/06/data-migration-log-events-admin-console.html)
