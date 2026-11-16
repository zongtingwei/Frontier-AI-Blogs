---
article_id: 875bbc8e37d0c3bc7980
source_content_hash: 74686698102860e6f2fa0bf95ed58553cd6d78af334976245159d05a329b8385
source_summary_hash: 57ad2e8bea8eeaa0417ab619739195d02e54ff677fe267cebaa987217e92ba4e
generated_at: '2026-11-16T11:35:42+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Additionally, the Graph API allows admins to grant access to Exchange
  calendar data only
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:44+00:00'
  input_hash: 68a98493f4a3bebf24418a0b791070fd93159bb7d2107428f2db7d1ac9629ed3
---

# Google Calendar adds Microsoft Graph API configuration for Office 365 interoperability

The blog introduced Microsoft Graph API configuration for interoperability between Google Calendar and Office 365 and recommended migrating existing EWS configurations; at the time, it stated that Microsoft would end EWS support beginning October 1, 2026. The updated administration interface supported endpoint selection, domain and role account configuration, shared role accounts for user availability and resource booking, step-by-step troubleshooting information, and a domain-to-endpoint table. The Graph API also allowed data access permissions to be limited to Exchange calendars.

## Practical use

Provides migration and configuration guidance for organizations using both Google and Microsoft calendars, including permission scope, role account reuse, and troubleshooting entry points.

## Evidence and limitations

This was a historical product and migration announcement and does not establish current EWS policy or migration completion. The gradual rollout began May 28, 2025, taking up to 15 days. Eligibility covered Business and Enterprise Starter, Standard, and Plus; Education Fundamentals, Standard, and Plus; Frontline Standard and Plus; and Nonprofits. End users needed to take no action.

[Source](https://workspaceupdates.googleblog.com/2025/05/calendar-interoperability-microsoft-office-365-with-microsoft-graph-api.html)
