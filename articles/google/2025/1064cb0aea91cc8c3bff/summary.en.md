---
article_id: 1064cb0aea91cc8c3bff
source_content_hash: c7202ad492e3d2d9e5433464b935e6a7398f15fce4e0c47005ad80370c98741c
source_summary_hash: 22c742525b1c6a53abfb6937aa806a451a77612b6735f2e583ff8bc8336eea1f
generated_at: '2026-11-16T11:36:46+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This tool can be run on Windows machines and supports migration from
  Microsoft on-premises Exchange servers.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:46+00:00'
  input_hash: 1a51cc60b4d4d1575418f10a0bc41fc731736a7ecd1a69f6bac2a2f312c3331b
---

# Legacy migration service ends support for new on-premises Microsoft Exchange migrations

The blog announced that, beginning May 31, 2025, the legacy Data Migration Service would stop supporting new migrations of email, calendar, and contact data from on-premises Microsoft Exchange servers, while migrations already underway could finish. Google recommended that administrators switch to Google Workspace Migration for Microsoft Exchange (GWMME), which could run on Windows machines. For Office 365 content from online sources, administrators could instead use the Exchange Online migration tool within the new data migration service.

## Practical use

It helped administrators distinguish migration paths for on-premises servers and online sources and plan a tool transition before the legacy service stopped accepting new migrations.

## Evidence and limitations

The change affected relevant migration workflows for all Workspace customers, with no action required from end users. The article provided no migration speed or completeness testing or detailed deployment instructions, and it did not state that ongoing migrations would be stopped.

[Source](https://workspaceupdates.googleblog.com/2025/05/upcoming-changes-for-microsoft-exchange-migrations.html)
